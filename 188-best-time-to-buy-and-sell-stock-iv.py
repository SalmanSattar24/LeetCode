# # 188 - Best Time to Buy and Sell Stock IV
#
# Difficulty: Hard
#
# You are given an integer array prices where prices[i] is the price of a given
# stock on the ith day, and an integer k.
#
# Find the maximum profit you can achieve. You may complete at most k
# transactions: i.e. you may buy at most k times and sell at most k times.
#
# Note: You may not engage in multiple transactions simultaneously (i.e., you must
# sell the stock before you buy again).
#
#
# Example 1:
#
#
# Input: k = 2, prices = [2,4,1] Output: 2 Explanation: Buy on day 1 (price = 2)
# and sell on day 2 (price = 4), profit = 4-2 = 2.
#
#
# Example 2:
#
#
# Input: k = 2, prices = [3,2,6,5,0,3] Output: 7 Explanation: Buy on day 2 (price
# = 2) and sell on day 3 (price = 6), profit = 6-2 = 4. Then buy on day 5 (price =
# 0) and sell on day 6 (price = 3), profit = 3-0 = 3.
#
#
#
# Constraints:
#
#
# 1 <= k <= 100 1 <= prices.length <= 1000 0 <= prices[i] <= 1000
#

class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        # Using a dictionary as a cache for memoization
        memo = {}

        def find_max_profit(day, transactions_left, holding_stock):
            # Base Cases
            if day >= n or transactions_left == 0:
                return 0

            # Check cache before computing
            state = (day, transactions_left, holding_stock)
            if state in memo:
                return memo[state]

            # --- Recursive Choices ---

            # Choice 1: Do nothing today
            res = find_max_profit(day + 1, transactions_left, holding_stock)

            if holding_stock:
                # Choice 2: Sell today
                # A transaction is complete, so we decrement transactions_left
                res = max(res, prices[day] + find_max_profit(day + 1, transactions_left - 1, False))
            else:
                # Choice 3: Buy today
                res = max(res, -prices[day] + find_max_profit(day + 1, transactions_left, True))

            # Store result in cache and return
            memo[state] = res
            return res

        # Initial call: Start on day 0, with k transactions, and not holding a stock.
        return find_max_profit(0, k, False)