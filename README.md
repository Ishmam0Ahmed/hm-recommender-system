# Two-stage fashion recommender on H&M (31.8M purchases)

For every customer, predict the 12 articles they will buy next week. It's built the way an e-commerce team would build it:

1. **Retrieval.** Five cheap candidate sources each propose about 20 articles per customer: buy-again, item-to-item co-purchase, ALS, BPR and a PyTorch **two-tower** model, plus best-sellers overall and by age band.
2. **Ranking.** A **LightGBM LambdaRank** model reorders the ~77 merged candidates using 55 user, item and user × item features.

Every model, from "most popular" up to the full two-stage system, is scored on **the same held-out week** with the competition metric (MAP@12) plus beyond-accuracy metrics.

**[Live demo →](https://ishmam0ahmed.github.io/hm-recommender-system/)**: a fitting room for 240 real validation customers. Pick a customer, see what they bought before, dress the rail with any of the 8 models, and see which recommendations they actually bought. The ranker's picks come with a plain-English "why", built from SHAP contributions.

---

## Results (validation week 2020-09-16 → 2020-09-22, 68,984 buyers)

| Model | MAP@12 | Recall@12 | Hit rate | Coverage | Best-seller share* |
|---|---:|---:|---:|---:|---:|
| Popular (all-time) | 0.0029 | 0.008 | 2.1% | 12 items | 75% |
| Popular (last week) | 0.0087 | 0.026 | 6.4% | 12 items | 83% |
| Buy-again | 0.0243 | 0.049 | 9.3% | 29.3% | 41% |
| Item-to-item CF | 0.0126 | 0.034 | 6.9% | 18.5% | 26% |
| ALS | 0.0182 | 0.045 | 8.9% | 2.9% | 51% |
| BPR | 0.0114 | 0.026 | 5.3% | 18.1% | 28% |
| Two-tower | 0.0140 | 0.039 | 8.9% | 5.5% | 66% |
| **Two-stage ranker** | **0.0382** | **0.081** | **15.9%** | 12.0% | 67% |

\*share of recommended slots taken by the top-1% best-selling articles (lower = less popularity bias).

![MAP@12 by model](results/figures/model_comparison.webp)

- **+57.1% MAP@12 over the best single model** (buy-again): +0.0139, paired bootstrap 95% CI +0.0132 to +0.0146.
- The ranker wins on every accuracy metric, but it **leans on best-sellers**: 67% of its slots go to the top-1% of articles, and it is less novel than buy-again, item-to-item or BPR (see `results/figures/accuracy_vs_novelty.webp`).
- **Retrieval is the bottleneck.** All sources together reach only **11.7%** of next week's purchases. 84.4% are never proposed by any source and 3.9% are brand-new articles that no history-based model can know. Of the 11.7% that are retrieved, the ranker puts 6.3% in the top 12.

![Where the misses come from](results/figures/error_breakdown.webp)

| Segment (purchases before the week) | Buyers | Ranker | Buy-again | Popular (last week) |
|---|---:|---:|---:|---:|
| cold (0) | 5,572 | 0.0080 | 0.0079 | 0.0079 |
| light (1–5) | 5,210 | 0.0455 | 0.0336 | 0.0085 |
| regular (6–25) | 17,124 | 0.0400 | 0.0252 | 0.0085 |
| heavy (26+) | 41,078 | 0.0407 | 0.0250 | 0.0090 |

**Cold start is not solved.** Without history, the ranker is level with "popular last week".

**What the ranker reads.** By gain, the top features are *time since you bought it* (15.8%), *sales this week* (9.9%), *trend* (6.8%) and *your shopping recency* (5.6%). By mean |SHAP|, *sales this week* moves scores the most. See `results/metrics/feature_importance.csv`.

## Honest caveats

- **Small numbers are normal.** Each buyer picks about 3.1 articles out of 105,542, so MAP@12 values are small. Read them relative to the baselines on the same week.
- **Not a leaderboard score.** The Kaggle competition scored a later, hidden week. Here the last public week is held out from all training and tuning, so the numbers are not directly comparable to the leaderboard.
- **One week, one split.** The bootstrap interval is over customers in a single (mid-September) week. Week-to-week variation isn't measured.
- **Popularity bias and coverage.** The ranker shows 12% of the catalogue. A real shop would want to watch the long tail.
- **The demo sample is stratified, not proportional.** Cold buyers are 15% of the 240 demo customers but 8% of the real week. Customer IDs are pseudonyms; only product names and categories are exported, no images.
- **Explanations explain the score.** The "why" text comes from per-item SHAP contributions mapped to phrases. It shows what pushed the model's score up, not why a person shops.

## How it works

```
transactions_train.csv (31.8M rows, 2018-09-20 → 2020-09-22)
  │  time-based split: 3 ranker training weeks (from 2020-08-26) → 1 validation week (2020-09-16)
  │  every candidate and feature for week c uses only purchases before c
  ▼
retrieval per customer
  buy-again (recency, half-life 21 d) · item-to-item (co-purchase cosine, 8 wk) · ALS · BPR (implicit, 12 wk)
  two-tower (PyTorch: last 20 items + profile  ↔  article ID + 11 metadata fields + TF-IDF/SVD text,
             in-batch softmax with logQ correction, retrained per cutoff)
  popular last week · popular in age band          → ~77 unique candidates, 11.7% of purchases
  ▼
LightGBM LambdaRank, 55 features (source ranks/scores, item sales & trend, user history, user × item affinity)
  trained on 3 labelled weeks, early-stopped on held-out customers (best iteration 198)
  ▼
top 12 → MAP@12 / Recall / NDCG / hit rate + coverage, novelty, best-seller share, diversity, per segment
```

Full run: 34.5 min on a 4-CPU Kaggle machine, 7.7 GB peak RAM.

## Repository

```
notebooks/hm_two_stage_recommender.ipynb  the full pipeline (Kaggle, CPU; FAST_MODE = 5% customer sample in ~10 min)
results/results_summary.txt                the run's printed summary
results/run_config.json                    every hyperparameter, library versions, the 55 features
results/metrics/                           model comparison, segments, candidate recall, error breakdown, feature importance, data profile
results/analysis/error_examples.md         real validation customers: hits, ranking misses, retrieval misses
results/demo/                              the 240-customer sample and article names used by the live demo
results/model/lgbm_ranker.txt              the trained LightGBM ranker
results/figures/                           the notebook's charts (WebP)
src/recmetrics.py                          AP@12, recall, NDCG, hit rate (standard library)
tests/test_results.py                      19 checks that the published numbers add up
scripts/build_site.py                      builds the GitHub Pages demo into docs/
```

## Reproduce

```bash
pip install pytest
pytest -q                       # segment metrics roll up to totals, error buckets match candidate recall,
                                # the ranker's gain matches the bootstrap line, the demo sample is complete
python scripts/build_site.py    # writes docs/; preview with: python -m http.server -d docs
```

To rerun the model: open the notebook on Kaggle, accept the competition rules once, set *Accelerator = None* and *Internet = On*, then *Save & Run All*. The data is attached with `kagglehub`, so there's nothing to add by hand.

## Data

[H&M Personalized Fashion Recommendations](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations) (Kaggle): `transactions_train.csv`, `articles.csv`, `customers.csv`. Product images are never loaded.

Code under the MIT License. Built by [Ishmam Ahmed](https://github.com/Ishmam0Ahmed).
