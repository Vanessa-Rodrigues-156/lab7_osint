import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.instagram_collector import fetch_instagram

class TestInstagramCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_instagram("vanessa", 5)
        print(f"Instagram response: {data}")
        if len(data) == 0:
            self.fail("No data from Instagram API")

if __name__ == '__main__':
    unittest.main()