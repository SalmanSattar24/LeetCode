# # 3535 - Find the Count of Monotonic Pairs I
#
# Difficulty: Hard
#
# You are given an array of positive integers nums of length n.
#
# We call a pair of non-negative integer arrays (arr1, arr2) monotonic if:
#
#
# The lengths of both arrays are n. arr1 is monotonically non-decreasing, in other
# words, arr1[0] <= arr1[1] <= ... <= arr1[n - 1]. arr2 is monotonically non-
# increasing, in other words, arr2[0] >= arr2[1] >= ... >= arr2[n - 1]. arr1[i] +
# arr2[i] == nums[i] for all 0 <= i <= n - 1.
#
#
# Return the count of monotonic pairs.
#
# Since the answer may be very large, return it modulo 109 + 7.
#
#
# Example 1:
#
#
# Input: nums = [2,3,2]
#
# Output: 4
#
# Explanation:
#
# The good pairs are:
#
#
# ([0, 1, 1], [2, 2, 1]) ([0, 1, 2], [2, 2, 0]) ([0, 2, 2], [2, 1, 0]) ([1, 2, 2],
# [1, 1, 0])
#
#
#
# Example 2:
#
#
# Input: nums = [5,5,5,5]
#
# Output: 126
#
#
#
# Constraints:
#
#
# 1 <= n == nums.length <= 2000 1 <= nums[i] <= 50
#

from functools import cache
from typing import List

class Solution:
    def countOfPairs(self, nums: List[int]) -> int:
        """
        Calculates the number of pairs of non-negative integer arrays (arr1, arr2)
        that satisfy the following conditions:
        1. The lengths of both arrays are the same as the length of the input array 'nums'.
        2. arr1 is monotonically non-decreasing (arr1[i] <= arr1[i+1]).
        3. arr2 is monotonically non-increasing (arr2[i] >= arr2[i+1]).
        4. arr1[i] + arr2[i] == nums[i] for all indices i.

        Args:
            nums (List[int]): An array of positive integers.

        Returns:
            int: The total count of such monotonic pairs.
        """

        # The `@cache` decorator from the `functools` module is used for memoization.
        # It stores the results of the `findPairs` function based on its input arguments.
        # This significantly optimizes the recursive solution by avoiding redundant computations
        # for the same subproblems.
        @cache
        def findPairs(index: int, prev_arr1: int, prev_arr2: int) -> int:
            """
            Recursively explores the possible values for elements of arr1 and arr2
            while ensuring the monotonic properties and the sum condition are met.

            Args:
                index (int): The current index being considered in the arrays (0-based).
                prev_arr1 (int): The value of the element at the previous index in arr1 (arr1[index-1]).
                                   For the first element (index 0), this will be 0.
                prev_arr2 (int): The value of the element at the previous index in arr2 (arr2[index-1]).
                                   For the first element (index 0), this is initialized to a value
                                   that doesn't restrict the initial choices.

            Returns:
                int: The number of valid ways to complete the arrays from the current index to the end.
            """
            # Base Case: If we have reached the end of the 'nums' array, it means we have
            # successfully constructed valid 'arr1' and 'arr2' arrays for all positions.
            # We return 1 to indicate that we have found one valid pair.
            if index == len(nums):
                return 1

            # Initialize a counter to store the number of valid ways from the current state.
            ans = 0

            # Iterate through all possible non-negative integer values for the current element of arr1 (arr1[index]).
            # The lower bound is 'prev_arr1' to ensure that arr1 is monotonically non-decreasing.
            # The upper bound is 'nums[index]' because arr1[index] + arr2[index] == nums[index] and arr2[index] must be non-negative.
            for current_arr1 in range(prev_arr1, nums[index] + 1):
                # Calculate the corresponding value for the current element of arr2 (arr2[index])
                # based on the sum condition.
                current_arr2 = nums[index] - current_arr1

                # Check if the current element of arr2 (current_arr2) maintains the
                # monotonically non-increasing order with respect to the previous element of arr2 (prev_arr2).
                if current_arr2 > prev_arr2:
                    # If the non-increasing condition for arr2 is violated, we skip this choice
                    # of current_arr1 and continue to the next iteration.
                    continue

                # If the current choices for arr1[index] and arr2[index] are valid,
                # recursively call 'findPairs' for the next index (index + 1).
                # The current 'current_arr1' becomes the 'prev_arr1' for the next step,
                # and 'current_arr2' becomes the 'prev_arr2' for the next step.
                ans += findPairs(index + 1, current_arr1, current_arr2)

            # Return the total number of valid ways found from the current state.
            return ans

        # Notes on the initial call to 'findPairs':
        # - 'index' starts at 0, indicating the beginning of the arrays.
        # - 'prev_arr1' starts at 0 because arr1 elements are non-negative, so the first element can be at least 0.
        # - 'prev_arr2' is initialized to 50. This is based on the constraint that 1 <= nums[i] <= 50.
        #   For the first element (index 0), there is no preceding arr2 element to compare with.
        #   By setting 'prev_arr2' to the maximum possible value of nums[i], we ensure that the
        #   non-increasing condition check (current_arr2 > prev_arr2) doesn't prematurely
        #   filter out valid initial values for arr1[0] and arr2[0].
        #   Essentially, for the first step, any valid non-negative arr2[0] (which will be <= nums[0] <= 50)
        #   will not be greater than the initial 'prev_arr2' of 50.
        
        # Final answer needs to be modded by MOD 
        MOD = 10**9 + 7
        return findPairs(0, 0, 50) % MOD