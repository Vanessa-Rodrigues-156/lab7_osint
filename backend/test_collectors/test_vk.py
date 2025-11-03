import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from collectors.vk_collector import fetch_vk

class TestVKCollector(unittest.TestCase):
    def test_fetch_data(self):
        data = fetch_vk("query", 5)
        print(f"VK response: {data}")
        # VK is neutralized, so expect empty
        self.assertEqual(len(data), 0, "VK should return empty list")

if __name__ == '__main__':
    unittest.main()