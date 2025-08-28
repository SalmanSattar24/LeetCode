# # 309 - Best Time to Buy and Sell Stock with Cooldown
#
# Difficulty: Medium
#
# You are given an array prices where prices[i] is the price of a given stock on
# the ith day.
#
# Find the maximum profit you can achieve. You may complete as many transactions
# as you like (i.e., buy one and sell one share of the stock multiple times) with
# the following restrictions:
#
#
# After you sell your stock, you cannot buy stock on the next day (i.e., cooldown
# one day).
#
#
# Note: You may not engage in multiple transactions simultaneously (i.e., you must
# sell the stock before you buy again).
#
#
# Example 1:
#
#
# Input: prices = [1,2,3,0,2] Output: 3 Explanation: transactions = [buy, sell,
# cooldown, buy, sell]
#
#
# Example 2:
#
#
# Input: prices = [1] Output: 0
#
#
#
# Constraints:
#
#
# 1 <= prices.length <= 5000 0 <= prices[i] <= 1000
#

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Calculates the maximum profit that can be achieved by buying and selling a stock
        with a one-day cooldown period after selling.

        Args:
            prices (List[int]): A list representing the stock prices on each day.

        Returns:
            int: The maximum profit achievable.
        """

        # L stores the length of the prices list, representing the number of days.
        L = len(prices)

        # If there are fewer than 2 days, no buy/sell transaction can be completed,
        # so the maximum profit is 0.
        if L < 2:
            return 0

        # 'memo' is a dictionary used for memoization to store the results of subproblems.
        # The keys of 'memo' will be a tuple representing the state (day, holding),
        # and the values will be the maximum profit achievable from that state.
        memo = {}

        def trade(day: int, holding: bool) -> int:
            """
            A recursive function to calculate the maximum profit achievable from a given
            'day' with a specific 'holding' status.

            Args:
                day (int): The current day index being considered.
                holding (bool): True if currently holding a stock, False otherwise.

            Returns:
                int: The maximum profit achievable from this state.
            """

            # Base case: If the current 'day' is beyond the last day, no more transactions
            # can be made, so the profit is 0.
            if day >= L:
                return 0

            # 'state' is a tuple representing the current state of our decision-making process:
            # the current 'day' and whether we are currently 'holding' a stock.
            state = (day, holding)

            # If the result for the current 'state' is already present in the 'memo' dictionary,
            # it means we have already computed the maximum profit for this state. We can
            # directly return the stored result to avoid redundant computations.
            if state in memo:
                return memo[state]

            # Initialize 'profit' with the option of doing nothing on the current day.
            # We move to the next day ('day + 1') with the same 'holding' status.
            profit = 0 + trade(day + 1, holding)

            # If we are currently holding a stock ('holding' is True):
            if holding:
                # We have the option to sell the stock on the current 'day'.
                # The profit from selling is the current price 'prices[day]'.
                # After selling, there is a one-day cooldown, so the next day we can
                # potentially buy is 'day + 2'. We transition to the state of not holding
                # any stock ('False'). We take the maximum of the current 'profit' (doing nothing)
                # and the profit from selling.
                profit = max(profit, prices[day] + trade(day + 2, False))

            # If we are not currently holding a stock ('holding' is False):
            else:
                # We have the option to buy the stock on the current 'day'.
                # The cost of buying is '-prices[day]'.
                # After buying, we move to the next day ('day + 1') and we are now holding
                # a stock ('True'). We take the maximum of the current 'profit' (doing nothing)
                # and the profit from buying.
                profit = max(profit, -prices[day] + trade(day + 1, True))

            # Store the calculated 'profit' for the current 'state' in the 'memo' dictionary
            # before returning it. This ensures that if we encounter the same state again,
            # we can retrieve the result directly.
            memo[state] = profit

            # Return the maximum profit achievable from the current 'state'.
            return profit

        # Initiate the trading process starting from the first day (day 0) and initially
        # not holding any stock (False).
        return trade(0, False)