"""Ranking metrics for top-K recommendation (standard library only).

These are the same definitions the notebook uses (section 3, `evaluate`):

* AP@K is the H&M competition metric: precision at each hit position,
  summed, divided by min(#items actually bought, K).
* Recall@K = hits / #items bought.
* NDCG@K uses binary relevance and the ideal DCG of min(#bought, K) hits.
* HitRate@K = 1 if at least one recommended item was bought.

The tests use them to recompute numbers from the exported demo sample and
to check that segment-level results add up to the published totals.
"""
from math import log2


def ap_at_k(recommended, actual, k=12):
    """Average precision at k (Kaggle H&M / MAP@12 definition)."""
    actual = set(actual)
    if not actual:
        return 0.0
    hits, score, seen = 0, 0.0, set()
    for i, item in enumerate(recommended[:k], start=1):
        if item in actual and item not in seen:
            hits += 1
            score += hits / i
        seen.add(item)
    return score / min(len(actual), k)


def recall_at_k(recommended, actual, k=12):
    actual = set(actual)
    if not actual:
        return 0.0
    return len(actual.intersection(recommended[:k])) / len(actual)


def ndcg_at_k(recommended, actual, k=12):
    actual = set(actual)
    if not actual:
        return 0.0
    dcg = sum(1 / log2(i + 1) for i, item in enumerate(recommended[:k], start=1) if item in actual)
    ideal = sum(1 / log2(i + 1) for i in range(1, min(len(actual), k) + 1))
    return dcg / ideal


def hit_at_k(recommended, actual, k=12):
    return float(bool(set(actual).intersection(recommended[:k])))


def mean_metric(fn, rec_lists, actual_lists, k=12):
    pairs = list(zip(rec_lists, actual_lists))
    return sum(fn(r, a, k) for r, a in pairs) / len(pairs) if pairs else 0.0


def weighted_mean(values, weights):
    """Customer-weighted average, used to roll segment metrics up to the total."""
    total = sum(weights)
    return sum(v * w for v, w in zip(values, weights)) / total


def relative_gain(new, base):
    return (new - base) / base
