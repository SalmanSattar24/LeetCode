# # 96 - Unique Binary Search Trees
#
# Difficulty: Medium
#
# Given an integer n, return the number of structurally unique BST's (binary
# search trees) which has exactly n nodes of unique values from 1 to n.
#
#
# Example 1:
#
#
# Input: n = 3 Output: 5
#
#
# Example 2:
#
#
# Input: n = 1 Output: 1
#
#
#
# Constraints:
#
#
# 1 <= n <= 19
#

class Solution:
    def numTrees(self, n: int) -> int:
        """
        num_trees[4] = num_trees[0] * num_trees[3] + here num_trees[4] is root
                     = num_trees[1] * num_trees[2] +
                     = num_trees[2] * num_trees[1] +
                     = num_trees[3] * num_trees[0] +
        """

        num_trees = [1] * (n + 1)
        # base cases:
        # num_trees[0] = 1
        # num_trees[1] = 1

        for nodes in range(2, n + 1):
            total_combo = 0
            for root in range(1, nodes + 1):
                left_nodes = root - 1
                right_nodes = nodes - root
                total_combo += num_trees[left_nodes] * num_trees[right_nodes]
            num_trees[nodes] = total_combo
        return num_trees[n]
