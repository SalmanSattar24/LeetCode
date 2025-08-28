# # 1025 - Minimum Cost For Tickets
#
# Difficulty: Medium
#
# You have planned some train traveling one year in advance. The days of the year
# in which you will travel are given as an integer array days. Each day is an
# integer from 1 to 365.
#
# Train tickets are sold in three different ways:
#
#
# a 1-day pass is sold for costs[0] dollars, a 7-day pass is sold for costs[1]
# dollars, and a 30-day pass is sold for costs[2] dollars.
#
#
# The passes allow that many days of consecutive travel.
#
#
# For example, if we get a 7-day pass on day 2, then we can travel for 7 days: 2,
# 3, 4, 5, 6, 7, and 8.
#
#
# Return the minimum number of dollars you need to travel every day in the given
# list of days.
#
#
# Example 1:
#
#
# Input: days = [1,4,6,7,8,20], costs = [2,7,15] Output: 11 Explanation: For
# example, here is one way to buy passes that lets you travel your travel plan: On
# day 1, you bought a 1-day pass for costs[0] = $2, which covered day 1. On day 3,
# you bought a 7-day pass for costs[1] = $7, which covered days 3, 4, ..., 9. On
# day 20, you bought a 1-day pass for costs[0] = $2, which covered day 20. In
# total, you spent $11 and covered all the days of your travel.
#
#
# Example 2:
#
#
# Input: days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15] Output: 17
# Explanation: For example, here is one way to buy passes that lets you travel
# your travel plan: On day 1, you bought a 30-day pass for costs[2] = $15 which
# covered days 1, 2, ..., 30. On day 31, you bought a 1-day pass for costs[0] = $2
# which covered day 31. In total, you spent $17 and covered all the days of your
# travel.
#
#
#
# Constraints:
#
#
# 1 <= days.length <= 365 1 <= days[i] <= 365 days is in strictly increasing
# order. costs.length == 3 1 <= costs[i] <= 1000
#

from typing import List

class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        """
        Calculates the minimum cost to travel on the given days using 1-day, 7-day, and 30-day passes.

        Args:
            days (List[int]): A list of days of the year (1 to 365) on which travel is planned.
            costs (List[int]): A list of costs for [1-day pass, 7-day pass, 30-day pass].

        Returns:
            int: The minimum cost to travel on all the specified days.
        """
        # 'memo' is a dictionary used for memoization to store the results of subproblems.
        # The keys of 'memo' will be the day of the year, and the values will be the
        # minimum cost to travel from that day onwards.
        memo = {}

        # 'travel_days' is a set containing all the days on which travel is planned.
        # Using a set allows for efficient checking of whether a given day is a travel day.
        travel_days = set(days)

        # 'max_travel' stores the last day of travel in the 'days' list. We only need
        # to consider days up to this point. If 'days' is empty, 'max_travel' is 0.
        max_travel = days[-1] if days else 0

        def backtrack(day: int) -> int:
            """
            Recursive function with memoization to calculate the minimum cost to travel
            from the given 'day' to the end of the travel period.

            Args:
                day (int): The current day of the year being considered.

            Returns:
                int: The minimum cost to travel from the current 'day' to the end.
            """
            # Base case: If the current 'day' is beyond the last travel day, it means
            # we have covered all the required travel, so the cost from this point is 0.
            if day > max_travel:
                return 0

            # Memoization check: If the minimum cost for the current 'day' has already
            # been calculated and stored in the 'memo' dictionary, we directly return
            # the stored value to avoid redundant computations.
            if day in memo:
                return memo[day]

            # Initialize 'cost' to infinity to ensure that the first valid cost we find
            # will be smaller.
            cost = float('inf')

            # Check if the current 'day' is a day on which travel is planned.
            if day in travel_days:
                # If it's a travel day, we have three options for buying a pass:

                # Option 1: Buy a 1-day pass. The cost is 'costs[0]', and we then need
                # to find the minimum cost for the remaining travel from the next day ('day + 1').
                cost = min(cost, costs[0] + backtrack(day + 1))

                # Option 2: Buy a 7-day pass. The cost is 'costs[1]', and this pass covers
                # travel for 7 consecutive days starting from the current 'day'. We then need
                # to find the minimum cost for the remaining travel from the day after the
                # pass expires ('day + 7').
                cost = min(cost, costs[1] + backtrack(day + 7))

                # Option 3: Buy a 30-day pass. The cost is 'costs[2]', and this pass covers
                # travel for 30 consecutive days starting from the current 'day'. We then need
                # to find the minimum cost for the remaining travel from the day after the
                # pass expires ('day + 30').
                cost = min(cost, costs[2] + backtrack(day + 30))
            else:
                # If the current 'day' is not a travel day, we don't need to buy any pass.
                # We simply move to the next day ('day + 1') and find the minimum cost from there.
                cost = backtrack(day + 1)

            # Store the calculated minimum 'cost' for the current 'day' in the 'memo' dictionary
            # before returning it. This ensures that if we encounter the same 'day' again
            # in our recursion, we can directly retrieve the result.
            memo[day] = cost

            # Return the minimum cost to travel from the current 'day' to the end.
            return cost

        # Start the backtracking process from day 1 (the first day of the year).
        return backtrack(1)