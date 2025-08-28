# # 560 - Subarray Sum Equals K
#
# Difficulty: Medium
#
# Given an array of integers nums and an integer k, return the total number of
# subarrays whose sum equals to k.
#
# A subarray is a contiguous non-empty sequence of elements within an array.
#
#
# Example 1: Input: nums = [1,1,1], k = 2 Output: 2 Example 2: Input: nums =
# [1,2,3], k = 3 Output: 2
#
#
# Constraints:
#
#
# 1 <= nums.length <= 2 * 104 -1000 <= nums[i] <= 1000 -107 <= k <= 107
#

from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        Calculates the total number of continuous subarrays whose sum equals k.
        Uses a hash map to store frequencies of cumulative prefix sums.

        Args:
            nums: A list of integers.
            k: The target sum.

        Returns:
            The total number of continuous subarrays summing to k.
        """

        # prefix_sums: Stores {cumulative_sum: frequency}.
        # Initialize with {0: 1} to handle subarrays starting at index 0
        # or when a prefix sum itself equals 'k'.
        prefix_sums = { 0 : 1 }

        # res: Counts the number of subarrays found that sum to 'k'.
        res = 0
        # cur_sum: Tracks the current cumulative sum from the start of the array.
        cur_sum = 0

        # Iterate through each number in the input list.
        for n in nums:
            # Update the current cumulative sum.
            cur_sum += n

            # Core Logic:
            # If sum(nums[0...j]) = cur_sum and sum(nums[0...i-1]) = prev_sum,
            # then sum(nums[i...j]) = cur_sum - prev_sum.
            # We want sum(nums[i...j]) = k, so cur_sum - prev_sum = k.
            # This means we are looking for a prev_sum = cur_sum - k.
            # 'diff' represents this needed 'prev_sum'.
            diff = cur_sum - k

            # If 'diff' (a previous cumulative sum) exists in 'prefix_sums',
            # it means there are 'prefix_sums[diff]' subarrays ending at the current
            # position whose sum is 'k'. Add this count to 'res'.
            res += prefix_sums.get(diff, 0)

            # Increment the frequency of the current cumulative sum ('cur_sum')
            # in the 'prefix_sums' map. This 'cur_sum' might be a 'diff' for future elements.
            prefix_sums[cur_sum] = 1 + prefix_sums.get(cur_sum, 0)

        # Return the total count of subarrays.
        return res

