# # 2891 - Maximum Beauty of an Array After Applying Operation
#
# Difficulty: Medium
#
# You are given a 0-indexed array nums and a non-negative integer k.
#
# In one operation, you can do the following:
#
#
# Choose an index i that hasn't been chosen before from the range [0, nums.length
# - 1]. Replace nums[i] with any integer from the range [nums[i] - k, nums[i] +
# k].
#
#
# The beauty of the array is the length of the longest subsequence consisting of
# equal elements.
#
# Return the maximum possible beauty of the array nums after applying the
# operation any number of times.
#
# Note that you can apply the operation to each index only once.
#
# A subsequence of an array is a new array generated from the original array by
# deleting some elements (possibly none) without changing the order of the
# remaining elements.
#
#
# Example 1:
#
#
# Input: nums = [4,6,1,2], k = 2 Output: 3 Explanation: In this example, we apply
# the following operations:
# - Choose index 1, replace it with 4 (from range [4,8]), nums = [4,4,1,2].
# - Choose index 3, replace it with 4 (from range [0,4]), nums = [4,4,1,4].
# After the applied operations, the beauty of the array nums is 3 (subsequence
# consisting of indices 0, 1, and 3). It can be proven that 3 is the maximum
# possible length we can achieve.
#
#
# Example 2:
#
#
# Input: nums = [1,1,1,1], k = 10 Output: 4 Explanation: In this example we don't
# have to apply any operations. The beauty of the array nums is 4 (whole array).
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 0 <= nums[i], k <= 105
#

class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        """
        Find length of longest beautiful subarray where any two elements can be made equal
        using operations of ±k.
        
        Args:
            nums: List of integers
            k: Maximum amount each number can be increased/decreased
            
        Returns:
            Length of longest beautiful subarray
            
        Time: O(nlogn) - due to sorting
        Space: O(1) - sorts in place
        """
        # Sort array to use sliding window on differences
        nums.sort()
        
        # Initialize sliding window pointers and result
        left = 0            # Left window boundary
        length = 0         # Track maximum window size
        
        # Expand window with right pointer
        for right in range(len(nums)):
            # If difference between max and min in window > 2k,
            # they cannot be made equal:
            # max can decrease by k
            # min can increase by k
            # so max difference must be ≤ 2k
            while nums[right] - nums[left] > 2 * k:
                left += 1   # Contract window from left
            
            # Current window is valid, update max length
            length = max(length, right - left + 1)
        
        return length

"""
Example walkthrough:
nums = [1,4,5,7], k = 2

After sort: [1,4,5,7]

1. right=0: window=[1], length=1
2. right=1: window=[1,4]
   4-1 ≤ 2*2, valid, length=2
3. right=2: window=[1,4,5]
   5-1 > 2*2, contract left
   window=[4,5], length=2
4. right=3: window=[4,5,7]
   7-4 ≤ 2*2, valid, length=3

Return 3
"""