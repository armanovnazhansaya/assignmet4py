"""
Test results:
test_analyse_twice (tests.test_analyser.TestAnalyser) ... ok
test_result_has_required_keys (tests.test_analyser.TestAnalyser) ... ok
test_result_is_not_empty (tests.test_analyser.TestAnalyser) ... ok
test_total_students (tests.test_analyser.TestAnalyser) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.002s

OK
"""

import unittest
import sys
import os

# Add parent directory to path to import analytics package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analytics.analyser import CountryAnalyser


class TestAnalyser(unittest.TestCase):
    
    def setUp(self):
        """Create sample data with 5 rows for testing"""
        self.sample = [
            {"GPA": "3.8", "sleep_hours": "7", "country": "USA", "final_exam_score": "95", "study_hours_per_day": "4"},
            {"GPA": "2.5", "sleep_hours": "5", "country": "India", "final_exam_score": "72", "study_hours_per_day": "2"},
            {"GPA": "3.9", "sleep_hours": "8", "country": "USA", "final_exam_score": "98", "study_hours_per_day": "5"},
            {"GPA": "1.8", "sleep_hours": "4", "country": "Canada", "final_exam_score": "55", "study_hours_per_day": "1"},
            {"GPA": "3.5", "sleep_hours": "6", "country": "India", "final_exam_score": "88", "study_hours_per_day": "3"},
        ]

    def test_result_is_not_empty(self):
        """Test that result dictionary is not empty after analyse()"""
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        """Test that total_students count is correct (5)"""
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result['total_students'], 5)

    def test_result_has_required_keys(self):
        """Test that result contains all required keys for Variant B"""
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        required_keys = ['total_countries', 'top_3', 'all_countries']
        for key in required_keys:
            self.assertIn(key, analyser.result, f"Missing key: {key}")

    def test_analyse_twice(self):
        """Test that analyse() can be called twice without errors"""
        analyser = CountryAnalyser(self.sample)
        analyser.analyse()
        first_result = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, first_result)


if os.name == '__main__':
    unittest.main()