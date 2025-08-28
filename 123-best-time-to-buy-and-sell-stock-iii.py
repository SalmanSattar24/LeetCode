# # 123 - Best Time to Buy and Sell Stock III
#
# Difficulty: Hard
#
# You are given an array prices where prices[i] is the price of a given stock on
# the ith day.
#
# Find the maximum profit you can achieve. You may complete at most two
# transactions.
#
# Note: You may not engage in multiple transactions simultaneously (i.e., you must
# sell the stock before you buy again).
#
#
# Example 1:
#
#
# Input: prices = [3,3,5,0,0,3,1,4] Output: 6 Explanation: Buy on day 4 (price =
# 0) and sell on day 6 (price = 3), profit = 3-0 = 3. Then buy on day 7 (price =
# 1) and sell on day 8 (price = 4), profit = 4-1 = 3.
#
# Example 2:
#
#
# Input: prices = [1,2,3,4,5] Output: 4 Explanation: Buy on day 1 (price = 1) and
# sell on day 5 (price = 5), profit = 5-1 = 4. Note that you cannot buy on day 1,
# buy on day 2 and sell them later, as you are engaging multiple transactions at
# the same time. You must sell before buying again.
#
#
# Example 3:
#
#
# Input: prices = [7,6,4,3,1] Output: 0 Explanation: In this case, no transaction
# is done, i.e. max profit = 0.
#
#
#
# Constraints:
#
#
# 1 <= prices.length <= 105 0 <= prices[i] <= 105
#

# Time Complexity: O(N)
# We perform three separate linear passes through the prices array, which simplifies to O(N).
#
# Space Complexity: O(N)
# We use two arrays, 'max_profit_from_left' and 'max_profit_from_right',
# each of size N, to store intermediate profit calculations.

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices:
            return 0

        num_days = len(prices)

        # --------------------------------------------------------------------------
        # Pass 1: Forward Pass (Left to Right)
        # --------------------------------------------------------------------------
        # Purpose: For each day, calculate the maximum profit possible from a single
        # transaction that occurs on or before that day.
        # `max_profit_from_left[i]` will store the max profit from one transaction
        # within the price range prices[0...i].
        # --------------------------------------------------------------------------
        max_profit_from_left = [0] * num_days
        
        # Track the lowest price seen so far as we iterate from the left.
        min_price_so_far = prices[0]

        # Start from the second day since no profit can be made on the first day alone.
        for i in range(1, num_days):
            # Update the lowest price found to date.
            min_price_so_far = min(min_price_so_far, prices[i])
            
            # Calculate the potential profit if we sell on the current day.
            current_profit = prices[i] - min_price_so_far
            
            # The max profit up to day 'i' is either the max profit from yesterday
            # or the profit from selling today, whichever is greater.
            max_profit_from_left[i] = max(max_profit_from_left[i - 1], current_profit)

        # --------------------------------------------------------------------------
        # Pass 2: Backward Pass (Right to Left)
        # --------------------------------------------------------------------------
        # Purpose: For each day, calculate the maximum profit possible from a single
        # transaction that occurs on or after that day.
        # `max_profit_from_right[i]` will store the max profit from one transaction
        # within the price range prices[i...n-1].
        # --------------------------------------------------------------------------
        max_profit_from_right = [0] * num_days
        
        # Track the highest price seen so far as we iterate from the right.
        max_price_so_far = prices[num_days - 1]

        # Start from the second to last day and move leftwards.
        for i in range(num_days - 2, -1, -1):
            # Update the highest price found to date (from the right).
            max_price_so_far = max(max_price_so_far, prices[i])
            
            # Calculate the potential profit if we buy on the current day
            # and sell at the highest price seen to the right.
            current_profit = max_price_so_far - prices[i]
            
            # The max profit from day 'i' onwards is either the max profit from tomorrow
            # or the profit from buying today, whichever is greater.
            max_profit_from_right[i] = max(max_profit_from_right[i + 1], current_profit)
            
        # --------------------------------------------------------------------------
        # Pass 3: Combine Results
        # --------------------------------------------------------------------------
        # Purpose: Find the maximum total profit by considering each day as a potential
        # "split point" between the two transactions. The first transaction must end
        # on or before day 'i', and the second must start on or after day 'i'.
        # --------------------------------------------------------------------------
        overall_max_profit = 0
        for i in range(num_days):
            # For each day 'i', the total profit is the sum of the max profit
            # possible before or on day 'i' and the max profit possible on or after day 'i'.
            total_profit_at_split_i = max_profit_from_left[i] + max_profit_from_right[i]
            
            # Update the overall maximum profit with the highest combined profit found.
            overall_max_profit = max(overall_max_profit, total_profit_at_split_i)
            
        return overall_max_profit