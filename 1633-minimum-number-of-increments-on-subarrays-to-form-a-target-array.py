# # 1633 - Minimum Number of Increments on Subarrays to Form a Target Array
#
# Difficulty: Hard
#
# You are given an integer array target. You have an integer array initial of the
# same size as target with all elements initially zeros.
#
# In one operation you can choose any subarray from initial and increment each
# value by one.
#
# Return the minimum number of operations to form a target array from initial.
#
# The test cases are generated so that the answer fits in a 32-bit integer.
#
#
# Example 1:
#
#
# Input: target = [1,2,3,2,1] Output: 3 Explanation: We need at least 3 operations
# to form the target array from the initial array. [0,0,0,0,0] increment 1 from
# index 0 to 4 (inclusive). [1,1,1,1,1] increment 1 from index 1 to 3 (inclusive).
# [1,2,2,2,1] increment 1 at index 2. [1,2,3,2,1] target array is formed.
#
#
# Example 2:
#
#
# Input: target = [3,1,1,2] Output: 4 Explanation: [0,0,0,0] -> [1,1,1,1] ->
# [1,1,1,2] -> [2,1,1,2] -> [3,1,1,2]
#
#
# Example 3:
#
#
# Input: target = [3,1,5,4,2] Output: 7 Explanation: [0,0,0,0,0] -> [1,1,1,1,1] ->
# [2,1,1,1,1] -> [3,1,1,1,1] -> [3,1,2,2,2] -> [3,1,3,3,2] -> [3,1,4,4,2] ->
# [3,1,5,4,2].
#
#
#
# Constraints:
#
#
# 1 <= target.length <= 105 1 <= target[i] <= 105
#

class Solution:
    """
    Solves minimum operations needed to form target array from zeros
    by counting necessary increments between adjacent elements.
    
    Time: O(n) - single pass through array
    Space: O(1) - constant extra space
    """
    def minNumberOperations(self, target: List[int]) -> int:
        # Base case - handle empty array or single element
        if not target:
            return 0
            
        # First element always needs its full value in operations
        operations = target[0]

        # For remaining elements:
        # If current > previous: need (current - previous) more operations
        # If current <= previous: no additional operations needed
        for i in range(1, len(target)):
            if target[i - 1] < target[i]:
                operations += target[i] - target[i - 1] 
        
        return operations
                

"""
Example walkthrough for [1,2,3,2,1]:

1. First element (1): needs 1 operation
   [0,0,0,0,0] -> [1,0,0,0,0]
   operations = 1

2. Second element (2): needs 1 more operation
   [1,0,0,0,0] -> [1,2,0,0,0] 
   operations = 2

3. Third element (3): needs 1 more operation
   [1,2,0,0,0] -> [1,2,3,0,0]
   operations = 3

4. Fourth element (2): no additional operations
   Already covered by previous operations
   operations = 3

5. Fifth element (1): no additional operations
   Already covered by previous operations
   operations = 3

Key insight: We only need to count "steps up" in the array,
since "steps down" are automatically covered by previous operations.
"""