# # 377 - Combination Sum IV
#
# Difficulty: Medium
#
# Given an array of distinct integers nums and a target integer target, return the
# number of possible combinations that add up to target.
#
# The test cases are generated so that the answer can fit in a 32-bit integer.
#
#
# Example 1:
#
#
# Input: nums = [1,2,3], target = 4 Output: 7 Explanation: The possible
# combination ways are: (1, 1, 1, 1) (1, 1, 2) (1, 2, 1) (1, 3) (2, 1, 1) (2, 2)
# (3, 1) Note that different sequences are counted as different combinations.
#
#
# Example 2:
#
#
# Input: nums = [9], target = 3 Output: 0
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 200 1 <= nums[i] <= 1000 All the elements of nums are
# unique. 1 <= target <= 1000
#
#
#
# Follow up: What if negative numbers are allowed in the given array? How does it
# change the problem? What limitation we need to add to the question to allow
# negative numbers?

from typing import List

class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        """
        Calculates the number of distinct combinations of numbers from the input list 'nums'
        that sum up to the given 'target'. The order of numbers in the combination matters,
        and numbers from 'nums' can be used multiple times.

        Args:
            nums (List[int]): A list of positive integers.
            target (int): The target sum.

        Returns:
            int: The number of distinct combinations that sum up to the target.
        """

        # 'memo' is a dictionary used for memoization to store the results of subproblems.
        # The keys of 'memo' will be the remaining target values, and the values will be
        # the number of combinations that can sum up to that remaining target.
        memo = {}

        def backtrack(remaining_target):

            # Base case 1: If the remaining target becomes 0, it means we have found a
            # valid combination that sums up to the original target. We return 1 to count this combination.
            if remaining_target == 0:
                return 1

            # Base case 2: If the remaining target becomes negative, it means the current
            # path cannot lead to a valid combination (as all numbers in 'nums' are positive).
            # We return 0 in this case.
            if remaining_target < 0:
                return 0

            # Memoization check: If the result for the current 'remaining_target' is already
            # present in the 'memo' dictionary, we directly return the stored value to avoid
            # redundant computations.
            if remaining_target in memo:
                return memo[remaining_target]

            # 'count' will store the number of combinations that can sum up to the
            # current 'remaining_target'.
            count = 0

            # Iterate through each number in the 'nums' list.
            for num in nums:
                # For each number, recursively call the 'backtrack' function with the
                # updated remaining target (remaining_target - num). The result of this
                # recursive call represents the number of combinations that can be formed
                # with the new remaining target. We add this to our 'count'.
                count += backtrack(remaining_target - num)

            # Store the calculated 'count' for the current 'remaining_target' in the 'memo'
            # dictionary before returning it. This ensures that if we encounter the same
            # 'remaining_target' again, we can directly retrieve the result.
            memo[remaining_target] = count

            # Return the total number of combinations found for the current 'remaining_target'.
            return count

        # Call the 'backtrack' function with the initial 'target' to start the process
        # of finding the total number of combinations.
        return backtrack(target)