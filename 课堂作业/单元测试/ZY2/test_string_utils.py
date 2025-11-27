import unittest
import string_utils

class TestStringUtils(unittest.TestCase):

    def test_reverse_string(self):
        self.assertEqual(string_utils.reverse_string("hello"), "olleh")
        self.assertEqual(string_utils.reverse_string("abc"), "cba")
        self.assertEqual(string_utils.reverse_string(""), "")

    def test_count_vowels(self):
        self.assertEqual(string_utils.count_vowels("hello"), 2)
        self.assertEqual(string_utils.count_vowels("AEIOU"), 5)
        self.assertEqual(string_utils.count_vowels("xyz"), 0)

    def test_is_palindrome(self):
        self.assertTrue(string_utils.is_palindrome("racecar"))
        self.assertTrue(string_utils.is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(string_utils.is_palindrome("hello"))

if __name__ == '__main__':
    unittest.main()