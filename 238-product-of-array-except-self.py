# # 238 - Product of Array Except Self
#
# Difficulty: Medium
#
# Given an integer array nums, return an array answer such that answer[i] is equal
# to the product of all the elements of nums except nums[i].
#
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit
# integer.
#
# You must write an algorithm that runs in O(n) time and without using the
# division operation.
#
#
# Example 1: Input: nums = [1,2,3,4] Output: [24,12,8,6] Example 2: Input: nums =
# [-1,1,0,-3,3] Output: [0,0,9,0,0]
#
#
# Constraints:
#
#
# 2 <= nums.length <= 105 -30 <= nums[i] <= 30 The input is generated such that
# answer[i] is guaranteed to fit in a 32-bit integer.
#
#
#
# Follow up: Can you solve the problem in O(1) extra space complexity? (The output
# array does not count as extra space for space complexity analysis.)

from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        Computes the product of all elements except self for each index in nums.
        Uses prefix and postfix multipliers to achieve O(n) time complexity with O(1) extra space.
        """

        L = len(nums)  # Get the length of the input array
        
        res = [1] * L  # Initialize result array with 1s
        
        prefix = 1  # Tracks cumulative product from the left
        
        # First pass: Compute prefix products
        for i in range(L):
            res[i] *= prefix  # Store the prefix product at index i
            prefix *= nums[i]  # Update prefix for the next index
        
        postfix = 1  # Tracks cumulative product from the right
        
        # Second pass: Compute postfix products and multiply with prefix values
        for j in reversed(range(L)):  # Iterate from right to left
            res[j] *= postfix  # Multiply current result by postfix product
            postfix *= nums[j]  # Update postfix for the next index
        
        return res  # Return the final computed array
