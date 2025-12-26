import unittest
import pandas as pd
from src.data_loader import load_matches_data, load_deliveries_data
from src.team_analysis import get_team_win_percentage, get_chase_vs_defend_stats
from src.batsman_analysis import get_top_run_scorers
from src.bowler_analysis import get_top_wicket_takers
from src.toss_impact import get_toss_win_match_win_correlation

class TestAnalysisMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matches = load_matches_data()
        cls.deliveries = load_deliveries_data()

    def test_team_win_percentage(self):
        win_pct = get_team_win_percentage(self.matches)
        self.assertFalse(win_pct.empty)
        self.assertTrue((win_pct['win_percentage'] <= 100.0).all())
        self.assertTrue((win_pct['win_percentage'] >= 0.0).all())

    def test_chase_vs_defend_totals(self):
        stats = get_chase_vs_defend_stats(self.matches)
        self.assertGreater(stats['chased_wins'], 0)
        self.assertGreater(stats['defended_wins'], 0)
        self.assertAlmostEqual(stats['chased_pct'] + stats['defended_pct'], 100.0, places=1)

    def test_top_batsman_metrics(self):
        top_bats = get_top_run_scorers(self.deliveries, top_n=5)
        self.assertEqual(len(top_bats), 5)
        self.assertIn('V Kohli', top_bats.index)
        self.assertGreater(top_bats.loc['V Kohli', 'runs'], 7000)

    def test_top_bowler_metrics(self):
        top_bowls = get_top_wicket_takers(self.deliveries, top_n=5)
        self.assertEqual(len(top_bowls), 5)
        self.assertIn('YS Chahal', top_bowls.index)
        self.assertGreater(top_bowls.loc['YS Chahal', 'wickets'], 150)

    def test_toss_correlation(self):
        corr = get_toss_win_match_win_correlation(self.matches)
        self.assertGreater(corr['correlation_pct'], 45.0)
        self.assertLess(corr['correlation_pct'], 60.0)

if __name__ == '__main__':
    unittest.main()
