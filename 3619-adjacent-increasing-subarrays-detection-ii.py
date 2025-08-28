# # 3619 - Adjacent Increasing Subarrays Detection II
#
# Difficulty: Medium
#
# Given an array nums of n integers, your task is to find the maximum value of k
# for which there exist two adjacent subarrays of length k each, such that both
# subarrays are strictly increasing. Specifically, check if there are two
# subarrays of length k starting at indices a and b (a < b), where:
#
#
# Both subarrays nums[a..a + k - 1] and nums[b..b + k - 1] are strictly
# increasing. The subarrays must be adjacent, meaning b = a + k.
#
#
# Return the maximum possible value of k.
#
# A subarray is a contiguous non-empty sequence of elements within an array.
#
#
# Example 1:
#
#
# Input: nums = [2,5,7,8,9,2,3,4,3,1]
#
# Output: 3
#
# Explanation:
#
#
# The subarray starting at index 2 is [7, 8, 9], which is strictly increasing. The
# subarray starting at index 5 is [2, 3, 4], which is also strictly increasing.
# These two subarrays are adjacent, and 3 is the maximum possible value of k for
# which two such adjacent strictly increasing subarrays exist.
#
#
#
# Example 2:
#
#
# Input: nums = [1,2,3,4,4,4,4,5,6,7]
#
# Output: 2
#
# Explanation:
#
#
# The subarray starting at index 0 is [1, 2], which is strictly increasing. The
# subarray starting at index 2 is [3, 4], which is also strictly increasing. These
# two subarrays are adjacent, and 2 is the maximum possible value of k for which
# two such adjacent strictly increasing subarrays exist.
#
#
#
#
# Constraints:
#
#
# 2 <= nums.length <= 2 * 105 -109 <= nums[i] <= 109
#

class Solution:
    def maxIncreasingSubarrays(self, nums: List[int]) -> int:
        """
        Find maximum length k where two adjacent increasing subarrays of length k exist.
        
        Args:
            nums: List of integers
            
        Returns:
            Maximum possible length k of adjacent increasing subarrays
        """
        # Initialize variables to track increasing sequences
        seq_lens = []      # Array to store lengths of increasing sequences
        prev = float('-inf')   # Previous number (start with -infinity to handle first element)
        curr_len = 0       # Current sequence length counter

        # Step 1: Find all increasing sequences
        for num in nums:
            # If current number breaks increasing sequence:
            # Example: [1,2,3,1] -> at second '1', breaks sequence
            if num <= prev:
                seq_lens.append(curr_len)  # Store length of completed sequence
                curr_len = 0               # Reset counter for new sequence
            
            curr_len += 1      # Increment sequence length
            prev = num         # Update previous number
        
        # Handle last sequence
        # Example: [1,2,3] -> need to append final length of 3
        if curr_len:
            seq_lens.append(curr_len)
        
        # Step 2: Find maximum valid length by:
        # a) Either taking longest sequence divided by 2
        #    Example: [1,2,3,4] -> 4//2 = 2 (can split into [1,2] and [3,4])
        # b) Or taking adjacent pairs minimum
        #    Example: [1,2,3][1,2] -> min(3,2) = 2
        res = max(seq_lens) // 2
        for i in range(1, len(seq_lens)):
            # Check each adjacent pair of sequences
            # Take minimum since both sequences must be at least that long
            res = max(res, min(seq_lens[i], seq_lens[i - 1]))

        return res


'''
Example walkthrough:

nums = [1,2,3,1,2,1,2,3]
seq_lens = [3,2,3]  # Three increasing sequences: [1,2,3], [1,2], [1,2,3]
res = max(3//2, min(3,2), min(2,3)) = max(1,2,2) = 2
'''