# # 189 - Rotate Array
#
# Difficulty: Medium
#
# Given an integer array nums, rotate the array to the right by k steps, where k
# is non-negative.
#
#
# Example 1:
#
#
# Input: nums = [1,2,3,4,5,6,7], k = 3 Output: [5,6,7,1,2,3,4] Explanation: rotate
# 1 steps to the right: [7,1,2,3,4,5,6] rotate 2 steps to the right:
# [6,7,1,2,3,4,5] rotate 3 steps to the right: [5,6,7,1,2,3,4]
#
#
# Example 2:
#
#
# Input: nums = [-1,-100,3,99], k = 2 Output: [3,99,-1,-100] Explanation: rotate 1
# steps to the right: [99,-1,-100,3] rotate 2 steps to the right: [3,99,-1,-100]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 -231 <= nums[i] <= 231 - 1 0 <= k <= 105
#
#
#
# Follow up:
#
#
# Try to come up with as many solutions as you can. There are at least three
# different ways to solve this problem. Could you do it in-place with O(1) extra
# space?
#

from typing import List

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """Rotates an array to the right by k steps in-place.
        
        Args:
            nums: The input list of integers.
            k: The number of steps to rotate.
        """
        
        L = len(nums)
        k %= L  # Normalize k in case k > len(nums) (k can be larger than array size)

        def reverse(start, end):
            """Reverses the sublist of nums from index l to r (inclusive) in-place."""
            left, right = start, end # Initialize left and right pointers for sublist reversal
            while left < right: # Iterate while left pointer is to the left of right pointer
                nums[left], nums[right] = nums[right], nums[left] # Swap elements at left and right pointers
                left += 1 # Move left pointer one step to the right
                right -= 1 # Move right pointer one step to the left

        # 1. Reverse the entire array
        # Example: [1, 2, 3, 4, 5] becomes [5, 4, 3, 2, 1]
        reverse(0, L - 1)
        # 2. Reverse the first k elements
        # Example (k = 2): [5, 4, 3, 2, 1] becomes [4, 5, 3, 2, 1]
        reverse(0, k - 1)
        # 3. Reverse the remaining elements
        # Example: [4, 5, 3, 2, 1] becomes [4, 5, 1, 2, 3] (rotated by 2)
        reverse(k, L - 1)
