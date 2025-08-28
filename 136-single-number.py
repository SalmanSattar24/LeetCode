# # 136 - Single Number
#
# Difficulty: Easy
#
# Given a non-empty array of integers nums, every element appears twice except for
# one. Find that single one.
#
# You must implement a solution with a linear runtime complexity and use only
# constant extra space.
#
#
# Example 1:
#
#
# Input: nums = [2,2,1]
#
# Output: 1
#
#
# Example 2:
#
#
# Input: nums = [4,1,2,1,2]
#
# Output: 4
#
#
# Example 3:
#
#
# Input: nums = [1]
#
# Output: 1
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 3 * 104 -3 * 104 <= nums[i] <= 3 * 104 Each element in the
# array appears twice except for one element which appears only once.
#

from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        Find number that appears only once in array
        Uses XOR properties:
        - n ^ n = 0 (number XOR itself = 0)
        - n ^ 0 = n (number XOR 0 = number)
        - XOR is commutative (order doesn't matter)
        """
        
        # Initialize result to 0 (XOR identity)
        result = 0

        # XOR each number with result
        # Pairs cancel out (become 0)
        # Single number remains
        for num in nums:
            result ^= num  # result = result XOR num
        
        return result

# Test cases:
# [2,2,1] -> 1
# [4,1,2,1,2] -> 4
# [1] -> 1