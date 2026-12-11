import unittest

from sortari import (
    bucket_sort,
    counting_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    radix_sort,
    selection_sort,
    tree_sort,
)


class SortingAlgorithmsTests(unittest.TestCase):
    def test_integer_sorts_handle_duplicates_negatives_and_empty_input(self) -> None:
        algorithms = (
            merge_sort,
            quick_sort,
            insertion_sort,
            selection_sort,
            counting_sort,
            bucket_sort,
            radix_sort,
            heap_sort,
            tree_sort,
        )
        values = [5, -3, 0, 5, -10, 2, 2, 1]
        expected = sorted(values)

        for algorithm in algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                original = values.copy()
                self.assertEqual(algorithm(values), expected)
                self.assertEqual(values, original)
                self.assertEqual(algorithm([]), [])
                self.assertEqual(algorithm([7]), [7])

    def test_bucket_sort_handles_fractional_values(self) -> None:
        values = [2.5, -1.25, 0.0, 2.5, 1.75]
        self.assertEqual(bucket_sort(values), sorted(values))
        self.assertEqual(values, [2.5, -1.25, 0.0, 2.5, 1.75])


if __name__ == "__main__":
    unittest.main()
