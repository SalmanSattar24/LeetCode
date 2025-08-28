# # 3643 - Zero Array Transformation II
#
# Difficulty: Medium
#
# You are given an integer array nums of length n and a 2D array queries where
# queries[i] = [li, ri, vali].
#
# Each queries[i] represents the following action on nums:
#
#
# Decrement the value at each index in the range [li, ri] in nums by at most vali.
# The amount by which each value is decremented can be chosen independently for
# each index.
#
#
# A Zero Array is an array with all its elements equal to 0.
#
# Return the minimum possible non-negative value of k, such that after processing
# the first k queries in sequence, nums becomes a Zero Array. If no such k exists,
# return -1.
#
#
# Example 1:
#
#
# Input: nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]
#
# Output: 2
#
# Explanation:
#
#
# For i = 0 (l = 0, r = 2, val = 1):
#
#
# Decrement values at indices [0, 1, 2] by [1, 0, 1] respectively. The array will
# become [1, 0, 1].
#
#
# For i = 1 (l = 0, r = 2, val = 1):
#
# Decrement values at indices [0, 1, 2] by [1, 0, 1] respectively. The array will
# become [0, 0, 0], which is a Zero Array. Therefore, the minimum value of k is 2.
#
#
#
#
#
# Example 2:
#
#
# Input: nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]
#
# Output: -1
#
# Explanation:
#
#
# For i = 0 (l = 1, r = 3, val = 2):
#
#
# Decrement values at indices [1, 2, 3] by [2, 2, 1] respectively. The array will
# become [4, 1, 0, 0].
#
#
# For i = 1 (l = 0, r = 2, val = 1):
#
# Decrement values at indices [0, 1, 2] by [1, 1, 0] respectively. The array will
# become [3, 0, 0, 0], which is not a Zero Array.
#
#
#
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 0 <= nums[i] <= 5 * 105 1 <= queries.length <= 105
# queries[i].length == 3 0 <= li <= ri < nums.length 1 <= vali <= 5
#

class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        L = len(nums)  # Store length of input array

        def possible(k):
            # Helper function to check if we can zero array using k queries
            
            # coverage array uses difference array technique
            # coverage[i] represents change in reduction at index i
            coverage = [0] * (L + 1)  # +1 for handling right boundary

            # Process first k queries to build difference array
            for q in range(k):
                l, r, val = queries[q]
                # Add val at start index
                coverage[l] += val
                # Subtract val at end+1 index to cancel effect
                coverage[r + 1] -= val
            
            # Sweep through array to get actual reductions at each position
            curr_coverage = 0  # Track running sum of reductions
            for i in range(L):
                # Add change at current position to running sum
                curr_coverage += coverage[i]

                # If reduction possible < number value, can't zero array
                if curr_coverage < nums[i]:
                    return False
            
            return True  # Can zero array with k queries

        # Binary search to find minimum k
        left, right = 0, len(queries)
        ans = -1  # Store result, -1 if impossible

        while left <= right:
            mid = (left + right) // 2

            if possible(mid):
                # If possible with mid queries, try fewer
                right = mid - 1
                ans = mid  # Store current valid answer
            else:
                # If not possible, need more queries
                left = mid + 1
        
        return ans
