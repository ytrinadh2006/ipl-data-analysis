import argparse
import sys
from pathlib import Path
from src.data_loader import load_matches_data, load_deliveries_data, get_dataset_summary
from src.team_analysis import get_team_win_percentage, get_chase_vs_defend_stats
from src.batsman_analysis import get_top_run_scorers
from src.bowler_analysis import get_top_wicket_takers
from src.visualization import generate_all_plots
from src.insights_generator import generate_text_insights

def main():
    parser = argparse.ArgumentParser(description="IPL Historical Data Analysis CLI")
    parser.add_argument("--all", action="store_true", help="Run full pipeline: load data, analyze, plot, and export insights")
    parser.add_argument("--team", action="store_true", help="Print team performance analytics")
    parser.add_argument("--player", action="store_true", help="Print top batsman and bowler leaderboards")
    parser.add_argument("--viz", action="store_true", help="Generate all high-resolution charts in output/graphs/")
    parser.add_argument("--report", action="store_true", help="Generate statistical insights report in output/insights.txt")
    
    args = parser.parse_args()
    
    # If no flags passed, run default summary
    run_all = args.all or not any([args.team, args.player, args.viz, args.report])
    
    print("\n" + "=" * 60)
    print("   *** INDIAN PREMIER LEAGUE (IPL) DATA ANALYTICS ***")
    print("=" * 60 + "\n")
    
    print("[1/4] Loading datasets...")
    matches = load_matches_data()
    deliveries = load_deliveries_data()
    summary = get_dataset_summary(matches, deliveries)
    print(f"Loaded {summary['total_matches']:,} matches and {summary['total_deliveries']:,} deliveries across {summary['seasons_count']} seasons.")
    
    if run_all or args.team:
        print("\n--- Top Teams by Win Percentage ---")
        print(get_team_win_percentage(matches).head(8)[['played', 'won', 'win_percentage']])
        chase = get_chase_vs_defend_stats(matches)
        print(f"\nChasing Wins: {chase['chased_wins']} ({chase['chased_pct']}%) | Defending Wins: {chase['defended_wins']} ({chase['defended_pct']}%)")
        
    if run_all or args.player:
        print("\n--- All-Time Top Run Scorers (Orange Cap) ---")
        print(get_top_run_scorers(deliveries, top_n=5)[['runs', 'balls_faced', 'strike_rate', 'sixes']])
        
        print("\n--- All-Time Top Wicket Takers (Purple Cap) ---")
        print(get_top_wicket_takers(deliveries, top_n=5)[['wickets', 'overs', 'economy', 'bowling_average']])
        
    if run_all or args.viz:
        print("\n[3/4] Generating analytical visualizations...")
        generate_all_plots(matches, deliveries)
        
    if run_all or args.report:
        print("\n[4/4] Exporting statistical insights report...")
        generate_text_insights(matches, deliveries)
        
    print("\n=== Pipeline execution completed successfully! ===\n")

if __name__ == "__main__":
    main()
