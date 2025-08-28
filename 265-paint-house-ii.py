# # 265 - Paint House II
#
# Difficulty: Hard
#
# There are a row of n houses, each house can be painted with one of the k colors.
# The cost of painting each house with a certain color is different. You have to
# paint all the houses such that no two adjacent houses have the same color.
#
# The cost of painting each house with a certain color is represented by an n x k
# cost matrix costs.
#
#
# For example, costs[0][0] is the cost of painting house 0 with color 0;
# costs[1][2] is the cost of painting house 1 with color 2, and so on...
#
#
# Return the minimum cost to paint all houses.
#
#
# Example 1:
#
#
# Input: costs = [[1,5,3],[2,9,4]] Output: 5 Explanation: Paint house 0 into color
# 0, paint house 1 into color 2. Minimum cost: 1 + 4 = 5; Or paint house 0 into
# color 2, paint house 1 into color 0. Minimum cost: 3 + 2 = 5.
#
#
# Example 2:
#
#
# Input: costs = [[1,3],[2,4]] Output: 5
#
#
#
# Constraints:
#
#
# costs.length == n costs[i].length == k 1 <= n <= 100 2 <= k <= 20 1 <=
# costs[i][j] <= 20
#
#
#
# Follow up: Could you solve it in O(nk) runtime?

from typing import List

class Solution:
    def minCostII(self, costs: List[List[int]]) -> int:
        """
        Calculates the minimum cost to paint all houses such that no two adjacent
        houses have the same color, given that there can be more than 3 colors.

        Args:
            costs (List[List[int]]): A list of lists where costs[i][j] is the cost
                                     of painting house i with color j.

        Returns:
            int: The minimum cost to paint all houses.
        """
        # Get the number of houses.
        houses = len(costs)
        # If there are no houses, the cost is 0.
        if houses == 0:
            return 0
        # Get the number of colors available.
        colors = len(costs[0])
        # If there are no colors, painting is impossible, but based on problem constraints, this won't happen.

        # 'dp' is a 1D array where dp[j] stores the minimum cost to paint up to the
        # current house, with the current house painted with color j.
        # It's initialized based on the costs of painting the first house.
        dp = [0] * colors

        # Iterate through each house, starting from the first house (index 0).
        for house in range(houses):
            # 'next_dp' is a temporary list to store the minimum costs for the next house.
            next_dp = []

            # Iterate through each possible color for the current 'house'.
            for current_color in range(colors):
                # Initialize the minimum cost to paint the current house with 'current_color'
                # to infinity.
                dp_val = float('inf')

                # Iterate through each possible color for the previous house.
                for prev_color in range(colors):
                    # If the current color is the same as the previous color, it violates
                    # the no-adjacent-same-color constraint, so we skip this case.
                    if current_color == prev_color:
                        continue

                    # Calculate the cost of painting the current house with 'current_color'
                    # by adding the cost of painting the current house with this color
                    # (costs[house][current_color]) to the minimum cost of painting the
                    # previous houses such that the previous house had 'prev_color' (dp[prev_color]).
                    # We take the minimum of these values across all possible previous colors.
                    dp_val = min(dp_val, costs[house][current_color] + dp[prev_color])

                # After considering all possible previous colors, 'dp_val' will hold the
                # minimum cost to paint up to the current 'house' with the current house
                # painted with 'current_color'. We append this value to 'next_dp'.
                next_dp.append(dp_val)

            # After iterating through all colors for the current house, 'next_dp' contains
            # the minimum costs to paint up to the current house ending with each color.
            # We update 'dp' to 'next_dp' to prepare for the next house.
            dp = next_dp

        # After iterating through all the houses, the 'dp' array will contain the minimum
        # cost to paint all houses, with the last house painted in each of the 'colors'.
        # The overall minimum cost is the minimum value in the 'dp' array.
        return min(dp)