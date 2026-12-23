# How to upload hm-recommender-system to GitHub

This zip holds a finished GitHub repository: the `hm-recommender-system/` folder. Claude is doing the upload with you through the browser; these notes are a backup if you ever want to do it by hand.

## Repository settings

- **Name:** `hm-recommender-system`
- **Visibility:** Public
- **Description:** Two-stage fashion recommender on 31.8M H&M purchases: 5 retrieval sources (buy-again, item-to-item, ALS, BPR, two-tower) + LightGBM LambdaRank. +57% MAP@12 over the best single model. Live demo.
- **Website:** https://ishmam0ahmed.github.io/hm-recommender-system/
- **Topics:** recommender-system, learning-to-rank, lightgbm, two-tower, collaborative-filtering, matrix-factorization, pytorch, ecommerce, machine-learning, kaggle, hm, python

## What each part is

| path | what it is |
|---|---|
| `README.md` | project page: results table, misses, segments, caveats |
| `notebooks/hm_two_stage_recommender.ipynb` | the Kaggle notebook you ran (full run, all 1.37M customers) |
| `results/results_summary.txt`, `results/run_config.json` | the run's summary, every hyperparameter and library version |
| `results/metrics/` | model comparison, segments, candidate recall, error breakdown, feature importance, data profile |
| `results/analysis/` | real validation examples: hits and misses |
| `results/demo/` | the 240-customer sample and article names behind the live demo |
| `results/model/lgbm_ranker.txt` | the trained LightGBM ranker |
| `results/figures/` | the notebook's charts (WebP) |
| `src/recmetrics.py` | AP@12, recall, NDCG, hit rate (standard library) |
| `tests/test_results.py` | 19 checks that the published numbers add up |
| `scripts/build_site.py`, `scripts/site_template.html` | build the fashion-rail themed demo into `docs/` |
| `.github/workflows/` | `tests.yml` (tests on every push) and `pages.yml` (deploys the demo) |

## Manual upload (only if needed)

1. Create the repo on github.com/new with the name and description above, Public, no README.
2. Settings → Pages → Source: **GitHub Actions**.
3. Upload the contents of the `hm-recommender-system/` folder (not the folder itself) with "Add file → Upload files" and commit.
4. The web uploader skips `.github`, so create the two workflow files with "Add file → Create new file":

`.github/workflows/tests.yml`
```yaml
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install pytest
      - run: pytest -q
      - run: python scripts/build_site.py
```

`.github/workflows/pages.yml`
```yaml
name: pages
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: python scripts/build_site.py
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: docs
      - id: deployment
        uses: actions/deploy-pages@v4
```

5. Open About (gear icon), paste the website and add the topics.
6. Check the Actions tab: both workflows should be green; the demo appears at the website address a minute later.
