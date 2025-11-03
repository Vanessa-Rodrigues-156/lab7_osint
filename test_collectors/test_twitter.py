import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.twitter_collector import fetch_twitter

class TestTwitterCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_twitter("AI", 5)
        print(f"Twitter response: {data}")
        if len(data) == 0:
            self.fail("No data from Twitter API")

if __name__ == '__main__':
    unittest.main()