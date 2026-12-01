import unittest
from main import sort_packages


class TestPackageSorter(unittest.TestCase):
    def test_known_destinations(self):
        packages = [
            {"id": "A", "label": "NORTH"},
            {"id": "B", "label": "SOUTH"},
            {"id": "C", "label": "EAST"},
        ]
        bins, results = sort_packages(packages)
        self.assertEqual(bins["NORTH_BIN"], ["A"])
        self.assertEqual(bins["SOUTH_BIN"], ["B"])
        self.assertEqual(bins["EAST_BIN"], ["C"])
        self.assertEqual(len(results), 3)

    def test_unknown_label_goes_to_reject(self):
        bins, _ = sort_packages([{"id": "X", "label": "WEST"}])
        self.assertEqual(bins["REJECT_BIN"], ["X"])

    def test_case_and_whitespace_handling(self):
        bins, _ = sort_packages([{"id": "Y", "label": " north "}])
        self.assertEqual(bins["NORTH_BIN"], ["Y"])


if __name__ == "__main__":
    unittest.main()
