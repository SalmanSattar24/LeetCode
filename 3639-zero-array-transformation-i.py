# # 3639 - Zero Array Transformation I
#
# Difficulty: Medium
#
# You are given an integer array nums of length n and a 2D array queries, where
# queries[i] = [li, ri].
#
# For each queries[i]:
#
#
# Select a subset of indices within the range [li, ri] in nums. Decrement the
# values at the selected indices by 1.
#
#
# A Zero Array is an array where all elements are equal to 0.
#
# Return true if it is possible to transform nums into a Zero Array after
# processing all the queries sequentially, otherwise return false.
#
#
# Example 1:
#
#
# Input: nums = [1,0,1], queries = [[0,2]]
#
# Output: true
#
# Explanation:
#
#
# For i = 0:
#
#
# Select the subset of indices as [0, 2] and decrement the values at these indices
# by 1. The array will become [0, 0, 0], which is a Zero Array.
#
#
#
#
#
# Example 2:
#
#
# Input: nums = [4,3,2,1], queries = [[1,3],[0,2]]
#
# Output: false
#
# Explanation:
#
#
# For i = 0:
#
#
# Select the subset of indices as [1, 2, 3] and decrement the values at these
# indices by 1. The array will become [4, 2, 1, 0].
#
#
# For i = 1:
#
# Select the subset of indices as [0, 1, 2] and decrement the values at these
# indices by 1. The array will become [3, 1, 0, 0], which is not a Zero Array.
#
#
#
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 0 <= nums[i] <= 105 1 <= queries.length <= 105
# queries[i].length == 2 0 <= li <= ri < nums.length
#

class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        n = len(nums)
        # Create prefix sum array with size n+1 to handle right boundary
        coverage = [0] * (n + 1)
        
        # Step 1: Use prefix sum technique
        # For each query range [l,r]:
        # Add +1 at start index (l) to indicate coverage starts
        # Add -1 at end+1 index (r+1) to indicate coverage ends
        for l, r in queries:
            coverage[l] += 1     # Start of range: increment
            coverage[r + 1] -= 1 # End of range: decrement
        
        # Step 2: Calculate running sum to get coverage at each index
        curr_coverage = 0
        for i in range(n):
            # Add current position's value to running sum
            curr_coverage += coverage[i]
            
            # Check if we have enough queries to reduce nums[i] to 0
            # curr_coverage represents how many queries can affect this position
            if curr_coverage < nums[i]:
                return False  # Not enough queries to reduce this number to 0
        
        return True

'''
Example walkthrough:
nums = [1,0,1], queries = [[0,2]]

coverage = [0,0,0,0]  (initial)
After query [0,2]: coverage = [1,0,0,-1]

Running sum calculation:
i=0: curr_coverage = 1 >= nums[0]=1 ✓
i=1: curr_coverage = 1 >= nums[1]=0 ✓
i=2: curr_coverage = 1 >= nums[2]=1 ✓
Return True
'''