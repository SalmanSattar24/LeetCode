# # 714 - Best Time to Buy and Sell Stock with Transaction Fee
#
# Difficulty: Medium
#
# You are given an array prices where prices[i] is the price of a given stock on
# the ith day, and an integer fee representing a transaction fee.
#
# Find the maximum profit you can achieve. You may complete as many transactions
# as you like, but you need to pay the transaction fee for each transaction.
#
# Note:
#
#
# You may not engage in multiple transactions simultaneously (i.e., you must sell
# the stock before you buy again). The transaction fee is only charged once for
# each stock purchase and sale.
#
#
#
# Example 1:
#
#
# Input: prices = [1,3,2,8,4,9], fee = 2 Output: 8 Explanation: The maximum profit
# can be achieved by:
# - Buying at prices[0] = 1
# - Selling at prices[3] = 8
# - Buying at prices[4] = 4
# - Selling at prices[5] = 9
# The total profit is ((8 - 1) - 2) + ((9 - 4) - 2) = 8.
#
#
# Example 2:
#
#
# Input: prices = [1,3,7,5,10,3], fee = 3 Output: 6
#
#
#
# Constraints:
#
#
# 1 <= prices.length <= 5 * 104 1 <= prices[i] < 5 * 104 0 <= fee < 5 * 104
#

class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        if not prices:
            return 0

        profit = 0
        # Start by "buying" at the first day's price.
        # Our current effective buy price (buy_price) represents the minimum cost to reach a sell that covers the fee.
        buy_price = prices[0]

        for price in prices[1:]:
            # If the next day's price is lower, update our buy_price.
            # This means if we can get the stock cheaper later, we adjust our entry point.
            if price < buy_price:
                buy_price = price

            # If selling the stock today is profitable (beyond the fee cost), we "sell".
            # We add the net profit (price - buy_price - fee).
            # Then update buy_price to (price - fee) to effectively remove the fee from this transaction,
            # so that if the price continues to rise, we capture additional profit without a separate fee charge.
            elif price > buy_price + fee:
                profit += price - buy_price - fee
                buy_price = price - fee  # Adjust the buy_price to lock-in the fee for this transaction.

        return profit