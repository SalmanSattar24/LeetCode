# # 179 - Largest Number
#
# Difficulty: Medium
#
# Given a list of non-negative integers nums, arrange them such that they form the
# largest number and return it.
#
# Since the result may be very large, so you need to return a string instead of an
# integer.
#
#
# Example 1:
#
#
# Input: nums = [10,2] Output: "210"
#
#
# Example 2:
#
#
# Input: nums = [3,30,34,5,9] Output: "9534330"
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 100 0 <= nums[i] <= 109
#

from typing import List
from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        """
        Arrange numbers to form largest possible number
        Time: O(nlogn) for sorting
        Space: O(n) for string conversion
        """
        # Convert all numbers to strings for comparison
        nums = [str(num) for num in nums]

        def compare(a: str, b: str) -> int:
            """
            Custom comparison function
            Returns:
                -1 if a+b > b+a (a should come first)
                1 if b+a > a+b (b should come first)
            Example: 
                a="3", b="30" -> "330" vs "303"
            """
            if a + b > b + a:
                return -1    # a should come first
            else:
                return 1     # b should come first
        
        # Sort using custom comparison
        nums.sort(key=cmp_to_key(compare))

        # Handle edge case: if largest number is 0, all are 0
        if nums[0] == '0':
            return '0'

        # Join sorted strings to form result
        return ''.join(nums)

# Test cases:
# [10,2] -> "210"
# [3,30,34,5,9] -> "9534330"
# [0,0] -> "0"