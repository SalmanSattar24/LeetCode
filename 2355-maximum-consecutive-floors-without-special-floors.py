# # 2355 - Maximum Consecutive Floors Without Special Floors
#
# Difficulty: Medium
#
# Alice manages a company and has rented some floors of a building as office
# space. Alice has decided some of these floors should be special floors, used for
# relaxation only.
#
# You are given two integers bottom and top, which denote that Alice has rented
# all the floors from bottom to top (inclusive). You are also given the integer
# array special, where special[i] denotes a special floor that Alice has
# designated for relaxation.
#
# Return the maximum number of consecutive floors without a special floor.
#
#
# Example 1:
#
#
# Input: bottom = 2, top = 9, special = [4,6] Output: 3 Explanation: The following
# are the ranges (inclusive) of consecutive floors without a special floor:
# - (2, 3) with a total amount of 2 floors.
# - (5, 5) with a total amount of 1 floor.
# - (7, 9) with a total amount of 3 floors.
# Therefore, we return the maximum number which is 3 floors.
#
#
# Example 2:
#
#
# Input: bottom = 6, top = 8, special = [7,6,8] Output: 0 Explanation: Every floor
# rented is a special floor, so we return 0.
#
#
#
# Constraints:
#
#
# 1 <= special.length <= 105 1 <= bottom <= special[i] <= top <= 109 All the
# values of special are unique.
#

from typing import List

class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: List[int]) -> int:
        """
        Finds the maximum number of consecutive floors without a special floor.
        
        Approach:
        - Sort the `special` floors.
        - Compute gaps between consecutive special floors.
        - Consider the gaps before the first special floor and after the last special floor.
        
        Complexity:
        - Sorting: O(N log N)
        - Iteration: O(N)
        - Overall: O(N log N)
        """
        special.sort()  # Sort special floors for efficient gap calculation
        max_gap = 0  # Track the largest gap

        # Consider the gap before the first special floor
        max_gap = max(max_gap, special[0] - bottom)

        # Consider gaps between consecutive special floors
        for i in range(1, len(special)):
            max_gap = max(max_gap, special[i] - special[i - 1] - 1)

        # Consider the gap after the last special floor
        max_gap = max(max_gap, top - special[-1])

        return max_gap
