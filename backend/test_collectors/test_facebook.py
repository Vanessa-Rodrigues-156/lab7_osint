import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.facebook_collector import fetch_facebook

class TestFacebookCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_facebook("vanessa", 5)
        print(f"Facebook response: {data}")
        if len(data) == 0:
            self.fail("No data from Facebook API")

if __name__ == '__main__':
    unittest.main()