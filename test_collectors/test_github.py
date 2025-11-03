import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.github_collector import fetch_github

class TestGitHubCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_github("vanessa", 5)
        print(f"GitHub response: {data}")
        if len(data) == 0:
            self.fail("No data from GitHub API")

if __name__ == '__main__':
    unittest.main()