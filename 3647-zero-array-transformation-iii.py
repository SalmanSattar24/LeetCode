# # 3647 - Zero Array Transformation III
#
# Difficulty: Medium
#
# You are given an integer array nums of length n and a 2D array queries where
# queries[i] = [li, ri].
#
# Each queries[i] represents the following action on nums:
#
#
# Decrement the value at each index in the range [li, ri] in nums by at most 1.
# The amount by which the value is decremented can be chosen independently for
# each index.
#
#
# A Zero Array is an array with all its elements equal to 0.
#
# Return the maximum number of elements that can be removed from queries, such
# that nums can still be converted to a zero array using the remaining queries. If
# it is not possible to convert nums to a zero array, return -1.
#
#
# Example 1:
#
#
# Input: nums = [2,0,2], queries = [[0,2],[0,2],[1,1]]
#
# Output: 1
#
# Explanation:
#
# After removing queries[2], nums can still be converted to a zero array.
#
#
# Using queries[0], decrement nums[0] and nums[2] by 1 and nums[1] by 0. Using
# queries[1], decrement nums[0] and nums[2] by 1 and nums[1] by 0.
#
#
#
# Example 2:
#
#
# Input: nums = [1,1,1,1], queries = [[1,3],[0,2],[1,3],[1,2]]
#
# Output: 2
#
# Explanation:
#
# We can remove queries[2] and queries[3].
#
#
# Example 3:
#
#
# Input: nums = [1,2,3,4], queries = [[0,3]]
#
# Output: -1
#
# Explanation:
#
# nums cannot be converted to a zero array even after using all the queries.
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
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        # candidates: min heap storing negatives of right endpoints of queries
        # that start at current index (negated for max heap behavior)
        candidates = []
        
        # chosen_candidates: min heap storing negatives of right endpoints 
        # of queries we've decided to use
        chosen_candidates = []

        # track number of queries we must use to zero the array
        used_queries = 0
        # current query index we're processing
        q = 0

        # Sort queries by left endpoint for sequential processing
        queries.sort(key=lambda x: x[0])
        
        # Process each position in nums array
        for idx in range(len(nums)):
            # Add all queries that start at current index to candidates
            while q < len(queries) and queries[q][0] == idx:
                # Store negative of right endpoint for max heap behavior
                heapq.heappush(candidates, -queries[q][1])
                q += 1
            
            # First use all previously chosen queries that cover current index
            # Each chosen query can decrement current position by 1
            nums[idx] -= len(chosen_candidates)

            # If number still isn't zero, try to use more queries from candidates
            # Only use queries whose right endpoint >= current index
            while nums[idx] > 0 and candidates and -candidates[0] >= idx:
                # Move best candidate (largest right endpoint) to chosen_candidates
                heapq.heappush(chosen_candidates, -heapq.heappop(candidates))
                used_queries += 1
                nums[idx] -= 1

            # If we still can't zero current position, it's impossible
            if nums[idx] > 0:
                return -1
            
            # Remove expired queries from chosen_candidates
            # (queries whose right endpoint < next index)
            while chosen_candidates and chosen_candidates[0] <= idx:
                heapq.heappop(chosen_candidates)
            
        # Return number of queries we can remove
        # (total queries minus queries we had to use)
        return len(queries) - used_queries

"""
Key concepts:
1. Uses two heaps:
   - candidates: available queries at current position
   - chosen_candidates: queries we've decided to use
   
2. Process positions left-to-right:
   - Add new queries starting at current position
   - Use existing chosen queries
   - If needed, choose more queries from candidates
   - Remove expired queries
   
3. Greedy approach:
   - Always choose queries with largest right endpoint
   - This maximizes potential for reuse in future positions
   
Time complexity: O(n log q) where n = len(nums), q = len(queries)
Space complexity: O(q) for the heaps
"""