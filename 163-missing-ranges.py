# # 163 - Missing Ranges
#
# Difficulty: Easy
#
# You are given an inclusive range [lower, upper] and a sorted unique integer
# array nums, where all elements are within the inclusive range.
#
# A number x is considered missing if x is in the range [lower, upper] and x is
# not in nums.
#
# Return the shortest sorted list of ranges that exactly covers all the missing
# numbers. That is, no element of nums is included in any of the ranges, and each
# missing number is covered by one of the ranges.
#
#
#
#
# Example 1:
#
#
# Input: nums = [0,1,3,50,75], lower = 0, upper = 99 Output:
# [[2,2],[4,49],[51,74],[76,99]] Explanation: The ranges are: [2,2] [4,49] [51,74]
# [76,99]
#
#
# Example 2:
#
#
# Input: nums = [-1], lower = -1, upper = -1 Output: [] Explanation: There are no
# missing ranges since there are no missing numbers.
#
#
#
# Constraints:
#
#
# -109 <= lower <= upper <= 109 0 <= nums.length <= 100 lower <= nums[i] <= upper
# All the values of nums are unique.
#

from typing import List

class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        """
        Find missing ranges in sorted array between lower and upper bounds
        Time: O(n) where n is length of nums
        Space: O(1) excluding output array
        """
        # Handle empty array case
        if not nums:
            return [[lower, upper]]
        
        result = []  # Store missing ranges

        # Check range before first number
        if lower < nums[0]:
            result.append([lower, nums[0] - 1])

        # Check gaps between consecutive numbers
        for i in range(len(nums) - 1):
            # Skip if numbers are consecutive
            if nums[i] == nums[i + 1] - 1:
                continue
            # Add missing range if gap exists
            else:
                result.append([nums[i] + 1, nums[i + 1] - 1])
        
        # Check range after last number
        if upper > nums[-1]:
            result.append([nums[-1] + 1, upper])

        return result

# Test cases:
# nums=[0,1,3,50,75], lower=0, upper=99 -> [[2,2],[4,49],[51,74],[76,99]]
# nums=[], lower=1, upper=1 -> [[1,1]]
# nums=[0], lower=0, upper=0 -> []