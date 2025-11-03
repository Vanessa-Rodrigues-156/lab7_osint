import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.snapchat_collector import fetch_snapchat

class TestSnapchatCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_snapchat("vanessa")
        print(f"Snapchat response: {data}")
        if len(data) == 0:
            self.fail("No data from Snapchat API")

if __name__ == '__main__':
    unittest.main()