"""Build the static demo into docs/ (standard library only).

Reads the exported results (results/metrics/*.csv, results/demo/*.json,
results_summary.txt), packs them into one compact JSON blob and embeds it
into scripts/site_template.html. No network, no third-party packages.
"""
import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
OUT = ROOT / "docs"

FRIENDLY = {
    "rep_score": "recently bought by you", "rep_rank": "recently bought by you", "ui_cnt": "you bought it before",
    "ui_days_since": "time since you bought it", "ui_pcode_other": "same product in another colour",
    "i2i_score": "bought together with your items", "i2i_rank": "bought together with your items",
    "als_score": "ALS taste match", "als_rank": "ALS taste match", "bpr_score": "BPR taste match",
    "bpr_rank": "BPR taste match", "tt_score": "two-tower taste match", "tt_rank": "two-tower taste match",
    "pop_rank": "best-seller last week", "agepop_rank": "popular in your age band",
    "n_sources": "proposed by several sources", "i_cnt_1w": "selling fast this week",
    "i_cnt_2w": "selling well lately", "i_cnt_4w": "selling well this month", "i_cnt_12w": "steady seller",
    "i_trend": "trending up", "i_days_since_first": "how new the item is", "i_days_since_last": "sold very recently",
    "ui_share_ptype": "a product type you buy often", "ui_share_index": "a department you shop in",
    "ui_share_colour": "a colour you buy often", "ui_share_garment": "a garment group you buy often",
    "ui_share_section": "a section you shop in", "ui_price_ratio": "in your usual price range",
    "ui_age_gap": "bought by people your age", "u_days_since_last": "your shopping recency",
    "u_cnt_all": "your purchase history", "u_cnt_4w": "how much you shopped this month",
    "u_price_mean": "your usual price range", "i_price_4w": "the item's price", "i_online_4w": "how it sells online",
    "i_buyer_age_4w": "the age of its buyers",
}
SOURCE_CODES = {"Buy-again": "B", "Item-to-item CF": "I", "ALS": "A", "BPR": "P", "Two-tower": "T",
                "Popular (last week)": "W", "Popular in age band": "G"}


def read_csv(name):
    with open(RES / "metrics" / name, newline="") as f:
        return list(csv.DictReader(f))


def num(r):
    return {k: (v if k in ("model", "segment", "source", "feature", "week") else round(float(v), 6)) for k, v in r.items()}


def main():
    demo = json.loads((RES / "demo/demo_customers.json").read_text())
    items = json.loads((RES / "demo/items.json").read_text())
    summary = (RES / "results_summary.txt").read_text()
    profile = json.loads((RES / "metrics/data_profile.json").read_text())
    cfg = json.loads((RES / "run_config.json").read_text())

    # ---- items: one table, customers refer to row numbers ----
    ids = sorted(items, key=int)
    pos = {a: i for i, a in enumerate(ids)}
    item_rows = [[items[a]["name"], items[a]["type"], items[a]["group"], items[a]["colour"],
                  items[a]["index_group"], items[a]["section"]] for a in ids]

    def ix(a):
        return pos[str(a)]

    customers = []
    for c in demo["customers"]:
        customers.append({
            "id": c["id"], "s": c["segment"], "age": c["age_band"], "np": c["n_past_purchases"],
            "h": [[ix(h["a"]), h["d"]] for h in c["history"]],
            "a": [ix(a) for a in c["actual"]],
            "r": {k: [ix(a) for a in v] for k, v in c["recs"].items()},
            "o": c["own_slots"],
            "w": {str(ix(a)): [w["text"], "".join(SOURCE_CODES[s] for s in w["sources"])] for a, w in c["why"].items()},
        })

    boot = re.search(r"ranker vs best single \((.+?)\): \+([\d.]+) MAP@12 \(95% CI \+([\d.]+) \.\. \+([\d.]+); \+([\d.]+)%\)",
                     summary)
    feats = read_csv("feature_importance.csv")
    data = {
        "meta": {"models": demo["meta"]["models"], "week": demo["meta"]["validation_week"],
                 "sampling": demo["meta"]["sampling"]},
        "items": item_rows,
        "customers": customers,
        "models": [num(r) for r in read_csv("model_comparison.csv")],
        "segments": [num(r) for r in read_csv("segment_metrics.csv")],
        "cand": [num(r) for r in read_csv("candidate_recall.csv")],
        "trainRecall": [num(r) for r in read_csv("train_week_candidate_recall.csv")],
        "errors": [num(r) for r in read_csv("error_breakdown.csv")],
        "features": [{"f": r["feature"], "gain": round(float(r["gain_pct"]), 3),
                      "shap": round(float(r["mean_abs_shap"]), 5),
                      "name": FRIENDLY.get(r["feature"], "the item's category" if r["feature"].startswith("a_") else r["feature"])}
                     for r in feats],
        "profile": profile,
        "boot": {"best": boot.group(1), "diff": float(boot.group(2)), "lo": float(boot.group(3)),
                 "hi": float(boot.group(4)), "pct": float(boot.group(5))},
        "run": {"best_iter": cfg["best_iteration"], "n_features": len(cfg["features"]),
                "runtime": re.search(r"total runtime ([\d.]+) min", summary).group(1),
                "ram": re.search(r"peak RAM ([\d.]+) GB", summary).group(1)},
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (ROOT / "scripts/site_template.html").read_text(encoding="utf-8")
    assert "/*__DATA__*/null" in html
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(html.replace("/*__DATA__*/null", blob), encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print(f"wrote {OUT / 'index.html'} ({(OUT / 'index.html').stat().st_size / 1024:.0f} KB; data {len(blob) / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
