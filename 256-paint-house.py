# # 256 - Paint House
#
# Difficulty: Medium
#
# There is a row of n houses, where each house can be painted one of three colors:
# red, blue, or green. The cost of painting each house with a certain color is
# different. You have to paint all the houses such that no two adjacent houses
# have the same color.
#
# The cost of painting each house with a certain color is represented by an n x 3
# cost matrix costs.
#
#
# For example, costs[0][0] is the cost of painting house 0 with the color red;
# costs[1][2] is the cost of painting house 1 with color green, and so on...
#
#
# Return the minimum cost to paint all houses.
#
#
# Example 1:
#
#
# Input: costs = [[17,2,17],[16,16,5],[14,3,19]] Output: 10 Explanation: Paint
# house 0 into blue, paint house 1 into green, paint house 2 into blue. Minimum
# cost: 2 + 5 + 3 = 10.
#
#
# Example 2:
#
#
# Input: costs = [[7,6,2]] Output: 2
#
#
#
# Constraints:
#
#
# costs.length == n costs[i].length == 3 1 <= n <= 100 1 <= costs[i][j] <= 20
#

from typing import List

class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        """
        Calculates the minimum cost to paint all houses such that no two adjacent
        houses have the same color.

        Args:
            costs (List[List[int]]): A list of lists where costs[i][j] is the cost
                                     of painting house i with color j (0, 1, or 2).

        Returns:
            int: The minimum cost to paint all houses.
        """
        # 'dp' is a list of size 3 that stores the minimum cost to paint the
        # last house with each of the three colors.
        # Initially, when no houses are painted (conceptually before the first house),
        # the cost is 0 for all colors.
        dp = [0, 0, 0]

        # Iterate through each house in the 'costs' list.
        for i in range(len(costs)):
            # For the current house 'i':

            # 'dp0' represents the minimum cost to paint the current house with color 0.
            # To achieve this, the previous house must have been painted with either color 1 or 2
            # (to satisfy the no-adjacent-same-color constraint).
            # We take the cost of painting the current house with color 0 (costs[i][0])
            # and add the minimum of the minimum costs of painting the previous house with color 1 or 2.
            dp0 = costs[i][0] + min(dp[1], dp[2])

            # 'dp1' represents the minimum cost to paint the current house with color 1.
            # Similarly, the previous house must have been painted with either color 0 or 2.
            dp1 = costs[i][1] + min(dp[0], dp[2])

            # 'dp2' represents the minimum cost to paint the current house with color 2.
            # The previous house must have been painted with either color 0 or 1.
            dp2 = costs[i][2] + min(dp[0], dp[1])

            # After calculating the minimum costs for painting the current house with each color,
            # we update the 'dp' list. Now, 'dp' will store the minimum cost to paint up to
            # the current house with the last house having color 0, 1, or 2 respectively.
            dp = [dp0, dp1, dp2]

        # After iterating through all the houses, the 'dp' list will contain the minimum cost
        # to paint all the houses with the last house painted in color 0, 1, or 2.
        # The overall minimum cost to paint all houses will be the minimum of these three values.
        return min(dp)