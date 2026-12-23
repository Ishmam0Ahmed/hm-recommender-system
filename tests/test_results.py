"""Checks that the published results are internally consistent.

Every test recomputes a number from the exported tables (or from the 240-customer
demo sample) instead of trusting the summary text. Run with `pytest -q`.
"""
import csv
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from recmetrics import (ap_at_k, hit_at_k, mean_metric, ndcg_at_k, recall_at_k,  # noqa: E402
                        relative_gain, weighted_mean)

RES = ROOT / "results"
SEGMENTS = ["cold (0)", "light (1-5)", "regular (6-25)", "heavy (26+)"]
MODELS = ["Popular (all-time)", "Popular (last week)", "Buy-again", "Item-to-item CF", "ALS", "BPR",
          "Two-tower", "Two-stage ranker"]


def rows(name):
    with open(RES / "metrics" / name, newline="") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def profile():
    return json.loads((RES / "metrics/data_profile.json").read_text())


@pytest.fixture(scope="module")
def models():
    return {r["model"]: {k: (float(v) if k != "model" else v) for k, v in r.items()} for r in rows("model_comparison.csv")}


@pytest.fixture(scope="module")
def summary():
    return (RES / "results_summary.txt").read_text()


@pytest.fixture(scope="module")
def demo():
    d = json.loads((RES / "demo/demo_customers.json").read_text())
    items = json.loads((RES / "demo/items.json").read_text())
    return d, items


# ---------------------------------------------------------------- metric definitions
def test_metric_definitions_on_toy_cases():
    # one item bought, found at rank 3 -> precision 1/3
    assert ap_at_k([5, 6, 7, 8], [7]) == pytest.approx(1 / 3)
    # two bought, hits at ranks 1 and 3 -> (1/1 + 2/3) / 2
    assert ap_at_k([1, 9, 2], [1, 2]) == pytest.approx((1 + 2 / 3) / 2)
    # bought more than 12 items: denominator is capped at 12
    assert ap_at_k(list(range(12)), list(range(20))) == pytest.approx(1.0)
    assert ap_at_k([1, 2, 3], [4]) == 0
    assert recall_at_k([1, 2, 3], [3, 4]) == 0.5
    assert ndcg_at_k([3, 1], [3]) == pytest.approx(1.0)
    assert ndcg_at_k([1, 3], [3]) == pytest.approx(1 / __import__("math").log2(3))
    assert hit_at_k([1, 2], [2, 9]) == 1.0
    # only the first 12 slots count
    assert ap_at_k(list(range(100, 112)) + [7], [7]) == 0


# ---------------------------------------------------------------- data profile and split
def test_data_profile_adds_up(profile):
    assert profile["transactions_used"] == profile["transactions_in_file"] == 31_788_324
    assert profile["customers_used"] == 1_371_980 and profile["articles"] == 105_542
    assert profile["val_purchase_pairs"] / profile["val_buyers"] == pytest.approx(profile["val_items_per_buyer"])
    assert profile["train_cutoffs"] == ["2020-08-26", "2020-09-02", "2020-09-09"]
    assert profile["val_start"] == "2020-09-16" and profile["date_end"] == "2020-09-22"


def test_segments_cover_every_validation_buyer(profile):
    seg = [r for r in rows("segment_metrics.csv") if r["model"] == "Two-stage ranker"]
    sizes = {r["segment"]: int(r["customers"]) for r in seg}
    assert list(sizes) == SEGMENTS
    assert sum(sizes.values()) == profile["val_buyers"]
    assert 100 * sizes["cold (0)"] / profile["val_buyers"] == pytest.approx(profile["val_pct_cold_buyers"])


# ---------------------------------------------------------------- model comparison
@pytest.mark.parametrize("metric", ["MAP@12", "Recall@12", "NDCG@12", "HitRate@12"])
def test_segment_metrics_roll_up_to_totals(models, metric):
    seg = rows("segment_metrics.csv")
    for m in MODELS:
        part = [r for r in seg if r["model"] == m]
        total = weighted_mean([float(r[metric]) for r in part], [int(r["customers"]) for r in part])
        assert total == pytest.approx(models[m][metric], rel=1e-9), (m, metric)


def test_ranker_beats_every_single_model(models, summary):
    singles = {m: v["MAP@12"] for m, v in models.items() if m != "Two-stage ranker"}
    best = max(singles, key=singles.get)
    assert best == "Buy-again"
    gain = relative_gain(models["Two-stage ranker"]["MAP@12"], singles[best])
    assert 100 * gain == pytest.approx(57.1, abs=0.05)
    m = re.search(r"\+([\d.]+) MAP@12 \(95% CI \+([\d.]+) \.\. \+([\d.]+); \+([\d.]+)%\)", summary)
    diff, lo, hi, pct = map(float, m.groups())
    assert diff == pytest.approx(models["Two-stage ranker"]["MAP@12"] - singles[best], abs=5e-6)
    assert lo < diff < hi and lo > 0                     # the gain is not zero at 95%
    assert pct == pytest.approx(100 * gain, abs=0.05)


def test_ranker_wins_every_metric_except_novelty(models):
    r = models["Two-stage ranker"]
    for metric in ["MAP@12", "Recall@12", "NDCG@12", "HitRate@12"]:
        assert all(r[metric] > v[metric] for m, v in models.items() if m != "Two-stage ranker")
    # ...but it pays in popularity bias: it is less novel than buy-again / i2i / BPR
    assert r["novelty_bits"] < models["Buy-again"]["novelty_bits"]
    assert r["head1pct_share"] > 60


def test_coverage_is_share_of_catalogue(models, profile):
    for m, v in models.items():
        assert 100 * v["coverage_items"] / profile["articles"] == pytest.approx(v["coverage_pct"]), m
    # popularity baselines recommend the same 12 items to everybody
    assert models["Popular (all-time)"]["coverage_items"] == 12
    assert models["Popular (last week)"]["coverage_items"] == 12


def test_summary_table_matches_csv(models, summary):
    for m, v in models.items():
        line = next(l for l in summary.splitlines() if l.startswith(m + " "))
        nums = [float(x) for x in line[len(m):].split()]
        assert nums[0] == pytest.approx(v["MAP@12"], abs=6e-6), m
        assert nums[1] == pytest.approx(v["Recall@12"], abs=6e-5), m
        assert nums[3] == pytest.approx(v["HitRate@12"], abs=6e-5), m


# ---------------------------------------------------------------- retrieval and misses
def test_error_breakdown_partitions_purchases(profile):
    for r in rows("error_breakdown.csv"):
        assert sum(float(r[k]) for k in ["hit", "ranking miss", "retrieval miss", "new item"]) == pytest.approx(100)
    allc = next(r for r in rows("error_breakdown.csv") if r["segment"] == "all customers")
    assert float(allc["new item"]) == pytest.approx(profile["val_pct_new_items"])
    assert float(allc["retrieval miss"]) > 80          # retrieval, not ranking, is the bottleneck


def test_hits_plus_ranking_misses_equal_candidate_recall():
    allc = next(r for r in rows("error_breakdown.csv") if r["segment"] == "all customers")
    union = next(r for r in rows("candidate_recall.csv") if r["source"] == "All sources (union)")
    assert float(allc["hit"]) + float(allc["ranking miss"]) == pytest.approx(100 * float(union["candidate_recall"]), abs=1e-6)


def test_union_beats_every_source_and_training_weeks_are_similar():
    cr = {r["source"]: float(r["candidate_recall"]) for r in rows("candidate_recall.csv")}
    union = cr.pop("All sources (union)")
    assert union > max(cr.values()) and union < sum(cr.values())   # sources overlap
    tw = [float(r["candidate_recall"]) for r in rows("train_week_candidate_recall.csv")]
    assert max(tw) - min(tw) < 0.01 and abs(union - sum(tw) / len(tw)) < 0.02


def test_feature_importance(summary):
    fi = rows("feature_importance.csv")
    assert sum(float(r["gain_pct"]) for r in fi) == pytest.approx(100)
    gains = [float(r["gain"]) for r in fi]
    assert gains == sorted(gains, reverse=True)
    top = re.search(r"top features \(gain %\): (.*)", summary).group(1).split(", ")
    assert [t.rsplit(" ", 1)[0] for t in top] == [r["feature"] for r in fi[:len(top)]]
    cfg = json.loads((RES / "run_config.json").read_text())
    assert len(fi) == len(cfg["features"]) == 55


# ---------------------------------------------------------------- demo sample
def test_demo_sample_is_stratified_and_complete(demo):
    d, items = demo
    cs = d["customers"]
    assert len(cs) == d["meta"]["n_customers"] == 240
    counts = {s: sum(c["segment"] == s for c in cs) for s in SEGMENTS}
    assert counts == {"cold (0)": 36, "light (1-5)": 72, "regular (6-25)": 72, "heavy (26+)": 60}
    used = {a for c in cs for lst in c["recs"].values() for a in lst} | {h["a"] for c in cs for h in c["history"]} \
        | {a for c in cs for a in c["actual"]}
    assert {str(a) for a in used} <= set(items)
    for c in cs:
        assert c["actual"], c["id"]                                   # every demo customer bought something
        assert all(len(v) == 12 and len(set(v)) == 12 for v in c["recs"].values())
        assert set(c["why"]) == {str(a) for a in c["recs"]["ranker"]}
        assert len(c["history"]) == min(c["n_past_purchases"], 12)
        assert (c["segment"] == "cold (0)") == (c["n_past_purchases"] == 0)


def test_demo_fallback_slots_are_last_weeks_bestsellers(demo):
    d, _ = demo
    for c in d["customers"]:
        pw = c["recs"]["pop_week"]
        for m, n in c["own_slots"].items():
            head = c["recs"][m][:n]
            assert c["recs"][m][n:] == [a for a in pw if a not in head][:12 - n], (c["id"], m)
        if c["segment"] == "cold (0)":
            assert c["own_slots"]["buy_again"] == 0        # nothing to buy again


def test_demo_meta_matches_published_metrics(demo, models):
    d, _ = demo
    for key, name in d["meta"]["models"].items():
        assert d["meta"]["metrics"][key]["MAP@12"] == pytest.approx(models[name]["MAP@12"], abs=6e-6)


def test_demo_sample_tells_the_same_story(demo):
    """Small sample, so only the ordering is checked: the ranker gets the most customers right."""
    d, _ = demo
    cs = d["customers"]
    hit = {k: mean_metric(hit_at_k, [c["recs"][k] for c in cs], [c["actual"] for c in cs]) for k in d["meta"]["models"]}
    assert max(hit, key=hit.get) == "ranker"
    assert hit["pop_all"] == min(hit.values())
    ap = mean_metric(ap_at_k, [c["recs"]["ranker"] for c in cs], [c["actual"] for c in cs])
    assert 0.01 < ap < 0.1
