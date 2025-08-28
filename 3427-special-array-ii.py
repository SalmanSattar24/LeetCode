# # 3427 - Special Array II
#
# Difficulty: Medium
#
# An array is considered special if every pair of its adjacent elements contains
# two numbers with different parity.
#
# You are given an array of integer nums and a 2D integer matrix queries, where
# for queries[i] = [fromi, toi] your task is to check that subarray
# nums[fromi..toi] is special or not.
#
# Return an array of booleans answer such that answer[i] is true if
# nums[fromi..toi] is special.
#
#
# Example 1:
#
#
# Input: nums = [3,4,1,2,6], queries = [[0,4]]
#
# Output: [false]
#
# Explanation:
#
# The subarray is [3,4,1,2,6]. 2 and 6 are both even.
#
#
# Example 2:
#
#
# Input: nums = [4,3,1,6], queries = [[0,2],[2,3]]
#
# Output: [false,true]
#
# Explanation:
#
#
# The subarray is [4,3,1]. 3 and 1 are both odd. So the answer to this query is
# false. The subarray is [1,6]. There is only one pair: (1,6) and it contains
# numbers with different parity. So the answer to this query is true.
#
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 1 <= nums[i] <= 105 1 <= queries.length <= 105
# queries[i].length == 2 0 <= queries[i][0] <= queries[i][1] <= nums.length - 1
#

class Solution:
    def isArraySpecial(self, nums: List[int], queries: List[List[int]]) -> List[bool]:
        # Get the length of the nums array
        L = len(nums)
        
        # Initialize a prefix array of length L with all zeros
        # The prefix array will store the cumulative count of adjacent elements
        # that have the same parity (both even or both odd) up to each index
        prefix = [0] * L
        
        # Build the prefix array by iterating through nums starting from index 1
        for i in range(1, L):
            # Check if the current element and the previous element have the same parity
            # nums[i] % 2 gives 0 for even numbers and 1 for odd numbers
            if nums[i] % 2 == nums[i - 1] % 2:
                # If they have the same parity, increment the count from the previous index by 1
                prefix[i] = prefix[i - 1] + 1
            else:
                # If they have different parity, keep the count the same as the previous index
                prefix[i] = prefix[i - 1]
        
        # Get the number of queries
        LQ = len(queries)
        # Initialize the result list with False for each query by default
        res = [False] * LQ
        
        # Iterate over each query to determine if the subarray specified is 'special'
        for index in range(LQ):
            # Extract the start and end indices of the current query
            start = queries[index][0]
            end = queries[index][1]
            
            # Calculate the number of adjacent pairs with the same parity within the query range
            # Using the prefix array:
            # The total count up to index 'end' minus the count up to index 'start'
            # gives the number of such pairs in the range [start, end]
            num_same_parity_pairs = prefix[end] - prefix[start]
            
            # If start == end, the subarray consists of a single element, 
            # so it's automatically 'special'
            # If the number of same parity pairs is zero, 
            # the subarray is 'special' as per the problem definition
            if num_same_parity_pairs == 0:
                # Mark the result for this query as True
                res[index] = True
            else:
                # If there are adjacent elements with the same parity, 
                # the subarray is not 'special'
                # The default value of False remains for this query
                pass
        
        # Return the list of boolean results for all queries
        return res