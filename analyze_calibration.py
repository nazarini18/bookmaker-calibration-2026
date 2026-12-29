"""Reproducible summary and optional chart generator for the
1.73M Bookmaker Odds Calibration Audit (2021-2026).

Data source:
  https://tvevents.org/sports-index/bookmaker-calibration-audit-2026/
  https://www.kaggle.com/datasets/nazarini/bookmaker-odds-calibration-audit-2026-1-73m
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"


def print_flb_summary(flb: pd.DataFrame) -> None:
    print("=== 1. Global Favorite-Longshot Bias (2026 Out-of-Sample) ===")
    min_row = flb.loc[flb["bias_2026_pct"].idxmin()]
    max_row = flb.loc[flb["bias_2026_pct"].idxmax()]
    print(
        f"Worst underdog bias : {min_row['prob_bin']} "
        f"| bias={min_row['bias_2026_pct']:+.2f}% "
        f"| z={min_row['z_score_2026']:+.1f} "
        f"| flat ROI={min_row['flat_roi_2026_pct']:+.2f}%"
    )
    print(
        f"Strongest fav bias  : {max_row['prob_bin']} "
        f"| bias={max_row['bias_2026_pct']:+.2f}% "
        f"| z={max_row['z_score_2026']:+.1f} "
        f"| flat ROI={max_row['flat_roi_2026_pct']:+.2f}%"
    )
    print()


def print_league_summary(leagues: pd.DataFrame) -> None:
    print("=== 2. TOP-5 Most Calibrated Leagues (N >= 250) ===")
    most = (
        leagues[leagues["matches_2026"] >= 250]
        .sort_values("ece_pct", ascending=True)
        .head(5)
    )
    print(
        most[["sport", "country", "league_name", "matches_2026", "avg_vig_pct", "ece_pct"]]
        .to_string(index=False)
    )
    print()

    print("=== 3. TOP-5 Least Calibrated Leagues (N >= 150) ===")
    least = (
        leagues[leagues["matches_2026"] >= 150]
        .sort_values("ece_pct", ascending=False)
        .head(5)
    )
    print(
        least[["sport", "country", "league_name", "matches_2026", "avg_vig_pct", "ece_pct"]]
        .to_string(index=False)
    )
    print()


def print_sports_summary(sports: pd.DataFrame) -> None:
    print("=== 4. TOP-5 Sports by ECE Improvement (Platt Scaling) ===")
    df = sports.copy()
    df["ece_gain_pp"] = (df["ece_pct"] - df["platt_calibrated_ece_pct"]).round(2)
    top_gain = df.sort_values("ece_gain_pp", ascending=False).head(5)
    print(
        top_gain[
            ["sport", "matches_2026", "ece_pct", "platt_calibrated_ece_pct", "ece_gain_pp"]
        ].to_string(index=False)
    )
    print()


def print_dropping_summary(dropping: pd.DataFrame) -> None:
    print("=== 5. Dropping Odds: Opening vs. Closing ROI (2026) ===")
    print(
        dropping[
            [
                "odds_move_bucket",
                "outcomes_2026",
                "flat_roi_open_pct",
                "flat_roi_close_pct",
            ]
        ].to_string(index=False)
    )
    print()


def generate_charts(flb: pd.DataFrame, dropping: pd.DataFrame) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Note: matplotlib is not installed; skipping chart generation.")
        return

    CHARTS_DIR.mkdir(exist_ok=True)

    # Chart 1: Favorite-Longshot Bias Curve (2026)
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#dc2626" if v < 0 else "#1d4ed8" for v in flb["bias_2026_pct"]]
    ax.bar(flb["prob_bin"], flb["bias_2026_pct"], color=colors, width=0.68)
    ax.axhline(0, color="#0f172a", linewidth=0.9)
    ax.set_title("Favorite-Longshot Bias (2026 Out-of-Sample, N=263,449 matches)")
    ax.set_xlabel("De-vigged Implied Probability Bin")
    ax.set_ylabel("Calibration Bias: Actual Win % - Market Prob % (pp)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    flb_path = CHARTS_DIR / "flb_curve_2026.png"
    fig.savefig(flb_path, dpi=140)
    plt.close(fig)

    # Chart 2: Dropping Odds Open vs Close ROI (2026)
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(dropping))
    width = 0.36
    ax.bar(
        [i - width / 2 for i in x],
        dropping["flat_roi_open_pct"],
        width=width,
        label="Opening Odds ROI (%)",
        color="#1d4ed8",
    )
    ax.bar(
        [i + width / 2 for i in x],
        dropping["flat_roi_close_pct"],
        width=width,
        label="Closing Odds ROI (%)",
        color="#dc2626",
    )
    ax.axhline(0, color="#0f172a", linewidth=0.9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(dropping["odds_move_bucket"], rotation=20, ha="right")
    ax.set_title("Dropping Odds: Opening vs. Closing Flat-Stake ROI (2026)")
    ax.set_ylabel("Flat-Stake ROI (%)")
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    drop_path = CHARTS_DIR / "dropping_odds_roi_2026.png"
    fig.savefig(drop_path, dpi=140)
    plt.close(fig)

    print(f"Charts saved to: {flb_path} and {drop_path}")


def main() -> None:
    flb = pd.read_csv(DATA_DIR / "global_flb_bins_2026.csv")
    leagues = pd.read_csv(DATA_DIR / "leagues_calibration_2026.csv")
    sports = pd.read_csv(DATA_DIR / "sports_calibration_2026.csv")
    dropping = pd.read_csv(DATA_DIR / "dropping_odds_2026.csv")

    print_flb_summary(flb)
    print_league_summary(leagues)
    print_sports_summary(sports)
    print_dropping_summary(dropping)
    generate_charts(flb, dropping)


if __name__ == "__main__":
    main()
