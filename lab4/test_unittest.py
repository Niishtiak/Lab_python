import unittest
from tasks import count_vowels, find_common_elements, is_prime, compress_string


class TestCountVowels(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg хзчш"), 0)

    def test_mixed_case_en_and_ru(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("ПрИвЕт МиР"), 3)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("123!@# aE? 45юЯ."), 4)


class TestFindCommonElements(unittest.TestCase):
    def test_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 3, 4], [3, 4, 5, 6]), [3, 4])

    def test_no_common_elements(self):
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([1, 2], []), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates_preserve_order(self):
        self.assertEqual(
            find_common_elements([4, 2, 2, 3, 4, 1], [3, 2, 4, 4]),
            [4, 2, 3],
        )


class TestIsPrime(unittest.TestCase):
    def test_edge_cases(self):
        for n in (-10, -1, 0, 1):
            self.assertFalse(is_prime(n))

    def test_small_primes(self):
        for n in (2, 3, 5, 7, 11, 13):
            self.assertTrue(is_prime(n))

    def test_composite_numbers(self):
        for n in (4, 6, 9, 15, 25, 100):
            self.assertFalse(is_prime(n))

    def test_large_primes(self):
        self.assertTrue(is_prime(104729))
        self.assertFalse(is_prime(104730))


class TestCompressString(unittest.TestCase):
    def test_long_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")

    def test_no_repeats_returns_original(self):
        self.assertEqual(compress_string("abcdef"), "abcdef")

    def test_single_char(self):
        self.assertEqual(compress_string("a"), "a")

    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    unittest.main()