# # 40 - Combination Sum II
#
# Difficulty: Medium
#
# Given a collection of candidate numbers (candidates) and a target number
# (target), find all unique combinations in candidates where the candidate numbers
# sum to target.
#
# Each number in candidates may only be used once in the combination.
#
# Note: The solution set must not contain duplicate combinations.
#
#
# Example 1:
#
#
# Input: candidates = [10,1,2,7,6,1,5], target = 8 Output: [ [1,1,6], [1,2,5],
# [1,7], [2,6] ]
#
#
# Example 2:
#
#
# Input: candidates = [2,5,2,1,2], target = 5 Output: [ [1,2,2], [5] ]
#
#
#
# Constraints:
#
#
# 1 <= candidates.length <= 100 1 <= candidates[i] <= 50 1 <= target <= 30
#

from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
        Finds all unique combinations in candidates where the candidate numbers sum to target.
        Each number in candidates may only be used once in each combination.
        The solution set must not contain duplicate combinations.

        Args:
            candidates (List[int]): A list of candidate numbers.
            target (int): The target sum.

        Returns:
            List[List[int]]: A list of unique combinations that sum up to the target.
        """
        # Sort the candidates array. This is crucial for efficiently skipping duplicate numbers
        # and for the early pruning optimization.
        candidates.sort()

        # 'result' will store the list of unique combinations that sum to the target.
        result = []

        def backtrack(combination: List[int], remaining: int, index: int):
            """
            Recursive backtracking function to find combinations.

            Args:
                combination (List[int]): The current combination being built.
                remaining (int): The remaining sum needed to reach the target.
                index (int): The starting index in the 'candidates' array to consider
                             numbers from for the current step. This prevents reusing
                             the same number within a single combination.
            """
            # Base Case 1: If the remaining sum is 0, we have found a valid combination.
            # Add a copy of the current combination to the result list.
            if remaining == 0:
                result.append(list(combination))
                return

            # Base Case 2: If the remaining sum is negative, it means the current
            # combination has exceeded the target, so we stop exploring this path.
            # Also, if we have considered all candidates (index reaches the end), we stop.
            if remaining < 0 or index == len(candidates):
                return

            # Iterate through the candidates from the current 'index' onwards.
            for i in range(index, len(candidates)):
                # Skip duplicate numbers to avoid duplicate combinations.
                # We only want to consider the first occurrence of a number at each level
                # of the recursion. If the current number is the same as the previous one
                # and we are not at the very beginning of our current exploration (i > index),
                # we skip it.
                if i > index and candidates[i] == candidates[i - 1]:
                    continue

                # Optimization: If the current candidate is greater than the remaining target,
                # since the candidates are sorted, any subsequent candidates will also be
                # greater than the remaining target. Therefore, we can stop exploring this branch.
                if candidates[i] > remaining:
                    break

                # Include the current candidate in the current combination.
                combination.append(candidates[i])

                # Recursively call backtrack to find the remaining part of the combination.
                # We move to the next index (i + 1) to ensure that each number is used only once.
                backtrack(combination, remaining - candidates[i], i + 1)

                # Backtrack: Remove the last added candidate from the current combination
                # to explore other possibilities.
                combination.pop()

        # Start the backtracking process with an empty combination, the initial target,
        # and starting the search from the beginning of the candidates array (index 0).
        backtrack([], target, 0)

        # Return the list of unique combinations found.
        return result