import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.snscrape_collector import fetch_twitter_scrape

class TestSnscrapeCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_twitter_scrape("OSINT", 5)
        print(f"Snscrape response: {data}")
        if len(data) == 0:
            self.fail("No data from Snscrape")

if __name__ == '__main__':
    unittest.main()