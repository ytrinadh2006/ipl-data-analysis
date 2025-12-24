from pathlib import Path
from typing import Optional
import pandas as pd
from .data_loader import get_dataset_summary
from .team_analysis import get_team_win_percentage, get_chase_vs_defend_stats
from .batsman_analysis import get_top_run_scorers, get_highest_individual_scores
from .bowler_analysis import get_top_wicket_takers, get_best_bowling_figures
from .toss_impact import get_toss_win_match_win_correlation, get_toss_decision_distribution

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"

def generate_text_insights(matches_df: pd.DataFrame, deliveries_df: pd.DataFrame, output_path: Optional[str] = None):
    """Generate statistical summary report into output/insights.txt."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = Path(output_path) if output_path else OUTPUT_DIR / "insights.txt"
    
    summary = get_dataset_summary(matches_df, deliveries_df)
    win_pct = get_team_win_percentage(matches_df).head(5)
    top_bats = get_top_run_scorers(deliveries_df, top_n=5)
    top_bowls = get_top_wicket_takers(deliveries_df, top_n=5)
    toss_corr = get_toss_win_match_win_correlation(matches_df)
    chase_stats = get_chase_vs_defend_stats(matches_df)
    high_knocks = get_highest_individual_scores(deliveries_df, top_n=3)
    best_spells = get_best_bowling_figures(deliveries_df, top_n=3)
    
    lines = [
        "=" * 70,
        "          IPL HISTORICAL DATA ANALYSIS - STATISTICAL INSIGHTS",
        "=" * 70,
        f"Total Matches Analyzed: {summary['total_matches']:,}",
        f"Total Deliveries Recorded: {summary['total_deliveries']:,}",
        f"Seasons Covered: {summary['seasons_range']} ({summary['seasons_count']} Seasons)",
        f"Total Runs Scored: {summary['total_runs']:,}",
        f"Total Wickets Taken: {summary['total_wickets']:,}",
        "-" * 70,
        "TOP 5 TEAMS BY WIN PERCENTAGE:",
    ]
    for team, row in win_pct.iterrows():
        lines.append(f"  * {team:30s} | Played: {int(row['played']):3d} | Won: {int(row['won']):3d} | Win Rate: {row['win_percentage']:.2f}%")
        
    lines.extend([
        "-" * 70,
        "ALL-TIME TOP 5 RUN SCORERS:",
    ])
    for batter, row in top_bats.iterrows():
        lines.append(f"  * {batter:20s} | Runs: {int(row['runs']):5d} | SR: {row['strike_rate']:6.2f} | 4s: {int(row['fours']):3d} | 6s: {int(row['sixes']):3d}")
        
    lines.extend([
        "-" * 70,
        "ALL-TIME TOP 5 WICKET TAKERS:",
    ])
    for bowler, row in top_bowls.iterrows():
        lines.append(f"  * {bowler:20s} | Wickets: {int(row['wickets']):3d} | Economy: {row['economy']:5.2f} | Avg: {row['bowling_average']:5.2f}")
        
    lines.extend([
        "-" * 70,
        "TOSS & MATCH OUTCOME DYNAMICS:",
        f"  * Toss Winner Match Win Rate: {toss_corr['correlation_pct']:.2f}%",
        f"  * Chasing Wins: {chase_stats['chased_wins']} ({chase_stats['chased_pct']}%)",
        f"  * Defending Wins: {chase_stats['defended_wins']} ({chase_stats['defended_pct']}%)",
        "-" * 70,
        "TOP RECORD INNINGS KNOCKS:",
    ])
    for _, row in high_knocks.iterrows():
        lines.append(f"  * {row['batter']:20s} : {int(row['score'])} off {int(row['balls'])} balls (SR: {row['strike_rate']})")
        
    lines.extend([
        "-" * 70,
        "TOP BOWLING SPELLS:",
    ])
    for _, row in best_spells.iterrows():
        lines.append(f"  * {row['bowler']:20s} : {int(row['wickets'])} wickets for {int(row['runs_conceded'])} runs")
        
    lines.append("=" * 70)
    
    text_content = "\n".join(lines)
    target.write_text(text_content, encoding="utf-8")
    print(f"Generated text insights at {target}")
    return text_content
