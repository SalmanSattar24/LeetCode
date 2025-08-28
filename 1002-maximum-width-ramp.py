# # 1002 - Maximum Width Ramp
#
# Difficulty: Medium
#
# A ramp in an integer array nums is a pair (i, j) for which i < j and nums[i] <=
# nums[j]. The width of such a ramp is j - i.
#
# Given an integer array nums, return the maximum width of a ramp in nums. If
# there is no ramp in nums, return 0.
#
#
# Example 1:
#
#
# Input: nums = [6,0,8,2,1,5] Output: 4 Explanation: The maximum width ramp is
# achieved at (i, j) = (1, 5): nums[1] = 0 and nums[5] = 5.
#
#
# Example 2:
#
#
# Input: nums = [9,8,1,0,1,9,4,0,4,1] Output: 7 Explanation: The maximum width
# ramp is achieved at (i, j) = (2, 9): nums[2] = 1 and nums[9] = 1.
#
#
#
# Constraints:
#
#
# 2 <= nums.length <= 5 * 104 0 <= nums[i] <= 5 * 104
#

from typing import List
from collections import deque

class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        """
        Find maximum width ramp in array
        Time: O(n) - single pass each direction
        Space: O(n) - for stack storage
        """
        # Initialize decreasing stack with (value, index) pairs
        decreasing_stack = deque()

        # Build monotonic decreasing stack - left to right
        for idx, num in enumerate(nums):
            # Add to stack if empty or maintains decreasing order
            if not decreasing_stack or decreasing_stack[-1][0] > num:
                decreasing_stack.append((num, idx))
        
        max_width = 0  # Track maximum width found

        # Scan array right to left for ramp ends
        for j in range(len(nums) - 1, -1, -1):
            # Check stack elements that could form valid ramp
            while decreasing_stack and decreasing_stack[-1][0] <= nums[j]:
                # Update max width if better found
                max_width = max(max_width, j - decreasing_stack[-1][1])
                # Remove used stack element
                decreasing_stack.pop()

        return max_width

# Test cases:
# [6,0,8,2,1,5] -> 4
# [9,8,1,0,1,9,4,0,4,1] -> 7
# [1,0] -> 0