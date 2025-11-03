import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.mastodon_collector import fetch_mastodon

class TestMastodonCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_mastodon("ai", 5)
        print(f"Mastodon response: {data}")
        if len(data) == 0:
            self.fail("No data from Mastodon API")

if __name__ == '__main__':
    unittest.main()