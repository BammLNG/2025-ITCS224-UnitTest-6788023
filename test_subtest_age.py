import unittest
from age import categorize_by_age

class TestIsChild(unittest.TestCase):
    def test_child_age(self):
        for number in range(0, 10):
            with self.subTest(number=number):
                category = categorize_by_age(number)
                print(f"{number} is considered as a {category}.")
                self.assertEqual(category, "Child")
    
    def test_Adult_age(self):
       for number in range(19, 66):
            with self.subTest(number=number):
                category = categorize_by_age(number)
                print(f"{number} is considered as a {category}.")
                self.assertEqual(category, "Adult")
    
    def test_Golden_age(self):
       for number in range(66, 151):
            with self.subTest(number=number):
                category = categorize_by_age(number)
                print(f"{number} is considered as a {category}.")
                self.assertEqual(category, "Golden age")

if __name__ == "__main__":
    unittest.main(verbosity=2)