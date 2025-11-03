import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.tiktok_collector import fetch_tiktok

class TestTikTokCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_tiktok("cybersecurity", 5)
        print(f"TikTok response: {data}")
        if len(data) == 0:
            self.fail("No data from TikTok API")

if __name__ == '__main__':
    unittest.main()