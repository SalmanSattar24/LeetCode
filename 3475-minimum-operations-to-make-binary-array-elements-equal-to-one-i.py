# # 3475 - Minimum Operations to Make Binary Array Elements Equal to One I
#
# Difficulty: Medium
#
# You are given a binary array nums.
#
# You can do the following operation on the array any number of times (possibly
# zero):
#
#
# Choose any 3 consecutive elements from the array and flip all of them.
#
#
# Flipping an element means changing its value from 0 to 1, and from 1 to 0.
#
# Return the minimum number of operations required to make all elements in nums
# equal to 1. If it is impossible, return -1.
#
#
# Example 1:
#
#
# Input: nums = [0,1,1,1,0,0]
#
# Output: 3
#
# Explanation: We can do the following operations:
#
#
# Choose the elements at indices 0, 1 and 2. The resulting array is nums =
# [1,0,0,1,0,0]. Choose the elements at indices 1, 2 and 3. The resulting array is
# nums = [1,1,1,0,0,0]. Choose the elements at indices 3, 4 and 5. The resulting
# array is nums = [1,1,1,1,1,1].
#
#
#
# Example 2:
#
#
# Input: nums = [0,1,1,1]
#
# Output: -1
#
# Explanation: It is impossible to make all elements equal to 1.
#
#
#
# Constraints:
#
#
# 3 <= nums.length <= 105 0 <= nums[i] <= 1
#

from typing import List

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        """
        Given a binary array nums, the goal is to make all elements equal to 1
        using the minimum number of operations. The operation allows flipping
        any three consecutive elements.

        Approach:
        - We iterate through the array and flip groups of three when necessary.
        - If nums[0] is 0, we must flip the first three elements.
        - We continue this process greedily, ensuring that every encountered 0
          is flipped using the earliest possible operation.

        Complexity:
        - Time Complexity: O(N), where N is the length of nums.
        - Space Complexity: O(1), since we modify nums in place.

        Edge Cases:
        - If nums contains only ones, return 0.
        - If it's impossible to make all elements 1, return -1.
        """

        N = len(nums)  # Length of the binary array
        summ = sum(nums)  # Count of ones in the array

        # If all elements are already 1, no operations are needed
        if summ == N:
            return 0

        # Initialize three pointers for tracking consecutive elements
        ptr1, ptr2, ptr3 = 0, 1, 2
        flips = 0  # Counter for the number of operations performed

        while ptr3 < N:  # Ensure we don't go out of bounds
            if nums[ptr1] == 0:  # If the first element in the window is 0, flip the group
                nums[ptr1] ^= 1  # Flip first element
                nums[ptr2] ^= 1  # Flip second element
                nums[ptr3] ^= 1  # Flip third element
                flips += 1  # Increment operation count

            # Move the window forward
            ptr1 += 1
            ptr2 += 1
            ptr3 += 1

        # If after all operations, the array is not fully 1s, return -1
        if sum(nums) != N:
            return -1

        return flips  # Return the minimum number of operations required
