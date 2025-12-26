import unittest
import pandas as pd
from src.data_loader import load_matches_data, load_deliveries_data, get_dataset_summary

class TestDataLoader(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matches = load_matches_data()
        cls.deliveries = load_deliveries_data()

    def test_matches_loaded(self):
        self.assertFalse(self.matches.empty)
        self.assertIn('winner', self.matches.columns)
        self.assertIn('season', self.matches.columns)

    def test_deliveries_loaded(self):
        self.assertFalse(self.deliveries.empty)
        self.assertIn('batsman_runs', self.deliveries.columns)
        self.assertIn('is_wicket', self.deliveries.columns)

    def test_franchise_normalization(self):
        teams = set(self.matches['team1'].dropna().unique())
        self.assertNotIn("Delhi Daredevils", teams)
        self.assertNotIn("Kings XI Punjab", teams)

    def test_summary_metrics(self):
        summary = get_dataset_summary(self.matches, self.deliveries)
        self.assertGreater(summary['total_matches'], 1000)
        self.assertGreater(summary['total_runs'], 200000)

if __name__ == '__main__':
    unittest.main()
