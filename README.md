# Bookmaker Odds Calibration Audit (2021–2026)

Reproducible dataset and Python summary script for our empirical audit of **1,731,493 verified pre-match events** (`1,468,044` train in 2021–2025; `263,449` out-of-sample test in 2026) across **22 sports** and **463 leagues**.

- **Full Study:** [TVEvents.org — Bookmaker Calibration Audit (2026)](https://tvevents.org/sports-index/bookmaker-calibration-audit-2026/)
- **Open CSV Dataset (Kaggle):** [bookmaker-odds-calibration-audit-2026-1-73m](https://www.kaggle.com/datasets/nazarini/bookmaker-odds-calibration-audit-2026-1-73m)
- **Zenodo (DOI):** [10.5281/zenodo.25764873](https://doi.org/10.5281/zenodo.25764873)
- **Hugging Face Dataset:** [live2sport/bookmaker-odds-calibration-audit-2026](https://huggingface.co/datasets/live2sport/bookmaker-odds-calibration-audit-2026)
- **Companion Release:** [Live2Sport.com News](https://live2sport.com/news/2026-bookmaker-calibration-audit-1-73m-matches)
- **Public JSON API & MCP:** [TVEvents.org Sports API](https://tvevents.org/sports-api.php)

## Key Findings (2026 Out-of-Sample)

- **Favorite-Longshot Bias:** Underdogs in the `10–20%` implied probability bin underperformed market probabilities by `-1.93%` (`z = -12.4`, `-20.80%` flat-stake ROI), while `80–90%` favorites outperformed by `+3.19%` (`z = +14.4`).
- **Most Calibrated League (`N >= 250`):** **MLB** (`0.71%` ECE, `4.10%` average vig across `2,458` games).
- **Handball Draw Tax:** Across `8,508` handball matches in 2026, draws were priced at `9.23%` yet occurred only `6.90%` of the time (`-34.12%` flat-stake ROI).
- **Dropping Odds vs. Closing Lines:** Outcomes whose odds dropped `> +20%` returned **`+28.08%` ROI at opening odds**, but **`-7.53%` at closing odds**.

## Files in `data/`

| File | Rows | Description |
| :--- | ---: | :--- |
| `global_flb_bins_2026.csv` | 10 | Decile implied-probability bins comparing 2021–2025 vs. 2026 bias, z-scores, and flat-stake ROI |
| `leagues_calibration_2026.csv` | 463 | League-level Brier score, log-loss, ECE, average vig, bookmaker count, and home bias |
| `sports_calibration_2026.csv` | 22 | Sport-level calibration metrics including pre- and post-Platt scaling ECE |
| `dropping_odds_2026.csv` | 5 | Opening vs. closing implied probabilities and flat-stake ROI by odds-movement bucket |

## Quickstart

```bash
pip install -r requirements.txt
python analyze_calibration.py
```

Running `analyze_calibration.py` prints the key calibration tables and, if `matplotlib` is installed, generates two charts under `charts/`:
- `charts/flb_curve_2026.png`
- `charts/dropping_odds_roi_2026.png`

## License & Disclaimer

- Code is released under the **MIT License**.
- Aggregated CSV datasets under `data/` are released under **CC BY 4.0** by **Live2Sport LLC**.
- **Informational Disclaimer:** TVEvents.org and Live2Sport LLC are independent sports data and analytics publishers, not betting operators. All statistics in this repository are strictly informational and historical.
