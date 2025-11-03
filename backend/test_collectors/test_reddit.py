import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.reddit_collector import fetch_reddit

class TestRedditCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_reddit("technology", 5)
        print(f"Reddit response: {data}")
        if len(data) == 0:
            self.fail("No data from Reddit API")

if __name__ == '__main__':
    unittest.main()