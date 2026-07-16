import unittest

from exercises.algorithms.solutions import (
    TreeNode,
    can_finish,
    count_islands,
    days_until_warmer,
    differential_test,
    group_anagrams,
    is_valid_parentheses,
    length_of_lis,
    level_order,
    longest_unique_substring,
    max_depth,
    min_coins,
    min_subarray_len,
    permutations,
    top_k_frequent,
    two_sum,
    two_sum_sorted,
)


class AlgorithmTests(unittest.TestCase):
    def test_array_hash_and_window_patterns(self) -> None:
        self.assertEqual(two_sum([2, 7, 11, 15], 9), (0, 1))
        self.assertEqual(two_sum_sorted([1, 2, 4, 7], 9), (1, 3))
        actual = {frozenset(group) for group in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])}
        expected = {
            frozenset({"eat", "tea", "ate"}),
            frozenset({"tan", "nat"}),
            frozenset({"bat"}),
        }
        self.assertEqual(actual, expected)
        self.assertEqual(longest_unique_substring("pwwkew"), 3)
        self.assertEqual(min_subarray_len(7, [2, 3, 1, 2, 4, 3]), 2)

    def test_stack_tree_heap_and_graph_patterns(self) -> None:
        self.assertTrue(is_valid_parentheses("([]{})"))
        self.assertFalse(is_valid_parentheses("([)]"))
        self.assertEqual(days_until_warmer([30, 40, 50, 60]), [1, 1, 1, 0])
        root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        self.assertEqual(max_depth(root), 3)
        self.assertEqual(level_order(root), [[1], [2, 3], [4]])
        self.assertEqual(set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)), {1, 2})
        self.assertEqual(count_islands([["1", "0"], ["0", "1"]]), 2)
        self.assertTrue(can_finish(2, [(1, 0)]))
        self.assertFalse(can_finish(2, [(1, 0), (0, 1)]))

    def test_backtracking_dynamic_programming_and_differential_testing(self) -> None:
        self.assertEqual(len(permutations([1, 2, 3])), 6)
        self.assertEqual(min_coins([1, 2, 5], 11), 3)
        self.assertEqual(length_of_lis([0, 1, 0, 3, 2, 3]), 4)
        differential_test(seed=7, cases=200)


if __name__ == "__main__":
    unittest.main()
