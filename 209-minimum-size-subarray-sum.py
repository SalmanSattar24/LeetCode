# # 209 - Minimum Size Subarray Sum
#
# Difficulty: Medium
#
# Given an array of positive integers nums and a positive integer target, return
# the minimal length of a subarray whose sum is greater than or equal to target.
# If there is no such subarray, return 0 instead.
#
#
# Example 1:
#
#
# Input: target = 7, nums = [2,3,1,2,4,3] Output: 2 Explanation: The subarray
# [4,3] has the minimal length under the problem constraint.
#
#
# Example 2:
#
#
# Input: target = 4, nums = [1,4,4] Output: 1
#
#
# Example 3:
#
#
# Input: target = 11, nums = [1,1,1,1,1,1,1,1] Output: 0
#
#
#
# Constraints:
#
#
# 1 <= target <= 109 1 <= nums.length <= 105 1 <= nums[i] <= 104
#
#
#
# Follow up: If you have figured out the O(n) solution, try coding another
# solution of which the time complexity is O(n log(n)).

from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        """
        Finds the minimum length of a contiguous subarray whose sum is at least 'target'.
        Uses a sliding window approach for O(n) time complexity.
        """

        # Step 1: Edge case - If the sum of all elements is less than target, return 0
        if sum(nums) < target:
            return 0

        # Step 2: Initialize variables
        min_len = float('inf')  # Stores the minimum subarray length found
        L = len(nums)  # Length of the input array

        left = 0  # Left pointer for the sliding window
        summ = 0  # Tracks the sum of the current window

        # Step 3: Iterate through the array using the right pointer
        for right in range(L):
            summ += nums[right]  # Expand the window by adding the current element
            
            # Step 4: Shrink the window while sum is >= target
            while summ >= target:
                min_len = min(min_len, right - left + 1)  # Update min_len if a smaller valid subarray is found
                summ -= nums[left]  # Remove the leftmost element to shrink the window
                left += 1  # Move the left pointer forward

        # Step 5: Return the minimum length found, or 0 if no valid subarray exists
        return min_len if min_len != float('inf') else 0
