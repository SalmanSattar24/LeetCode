# # 1130 - Last Stone Weight II
#
# Difficulty: Medium
#
# You are given an array of integers stones where stones[i] is the weight of the
# ith stone.
#
# We are playing a game with the stones. On each turn, we choose any two stones
# and smash them together. Suppose the stones have weights x and y with x <= y.
# The result of this smash is:
#
#
# If x == y, both stones are destroyed, and If x != y, the stone of weight x is
# destroyed, and the stone of weight y has new weight y - x.
#
#
# At the end of the game, there is at most one stone left.
#
# Return the smallest possible weight of the left stone. If there are no stones
# left, return 0.
#
#
# Example 1:
#
#
# Input: stones = [2,7,4,1,8,1] Output: 1 Explanation: We can combine 2 and 4 to
# get 2, so the array converts to [2,7,1,8,1] then, we can combine 7 and 8 to get
# 1, so the array converts to [2,1,1,1] then, we can combine 2 and 1 to get 1, so
# the array converts to [1,1,1] then, we can combine 1 and 1 to get 0, so the
# array converts to [1], then that's the optimal value.
#
#
# Example 2:
#
#
# Input: stones = [31,26,33,21,40] Output: 5
#
#
#
# Constraints:
#
#
# 1 <= stones.length <= 30 1 <= stones[i] <= 100
#

from typing import List

class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        """
        Calculates the minimum possible weight of the last stone after optimally smashing stones.

        Args:
            stones: A list of integers representing the weights of the stones.

        Returns:
            The minimum possible weight of the last remaining stone.
        """
        memo = {}

        def backtrack(index, summ):
            """
            Recursive helper function to explore different combinations of adding/subtracting stones
            to minimize the final sum.

            Args:
                index: The index of the current stone being considered.
                summ: The current accumulated sum of stone weights.

            Returns:
                The minimum absolute value of sum that can be achieved from the current state.
            """
            if index == len(stones):
                return abs(summ)  # Base case: Return absolute sum when all stones are processed

            state = (index, summ)
            if state in memo:
                return memo[state]

            weight = stones[index]

            # Explore two choices: add or subtract the current stone
            added = backtrack(index + 1, summ + weight)
            removed = backtrack(index + 1, summ - weight)

            # Store the minimum of absolute value of the two choices in memo
            memo[state] = min(added, removed)
            return memo[state]

        # Start the backtracking process with initial index 0 and sum 0
        return backtrack(0, 0)
