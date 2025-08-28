# # 121 - Best Time to Buy and Sell Stock
#
# Difficulty: Easy
#
# You are given an array prices where prices[i] is the price of a given stock on
# the ith day.
#
# You want to maximize your profit by choosing a single day to buy one stock and
# choosing a different day in the future to sell that stock.
#
# Return the maximum profit you can achieve from this transaction. If you cannot
# achieve any profit, return 0.
#
#
# Example 1:
#
#
# Input: prices = [7,1,5,3,6,4] Output: 5 Explanation: Buy on day 2 (price = 1)
# and sell on day 5 (price = 6), profit = 6-1 = 5. Note that buying on day 2 and
# selling on day 1 is not allowed because you must buy before you sell.
#
#
# Example 2:
#
#
# Input: prices = [7,6,4,3,1] Output: 0 Explanation: In this case, no transactions
# are done and the max profit = 0.
#
#
#
# Constraints:
#
#
# 1 <= prices.length <= 105 0 <= prices[i] <= 104
#

# Stock trading problem - find maximum profit from one buy/sell transaction
# Uses single pass through prices array while tracking minimum price seen

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Find maximum profit possible from single buy/sell transaction
        Time: O(n) - one pass through prices
        Space: O(1) - only tracking two variables
        """
        # Track maximum profit seen so far
        max_profit = 0
        
        # Track minimum price seen so far
        # Initialize to infinity so first price will become minimum
        min_price = float('inf')

        # Process each price in sequence
        for price in prices:
            # Case 1: Found new minimum price
            # Update min_price to enable higher future profits
            if price < min_price:
                min_price = price
            
            # Case 2: Current price gives better profit
            # Calculate profit using (current price - minimum price seen)
            # Update max_profit if this profit is higher
            elif price - min_price > max_profit:
                max_profit = price - min_price
        
        return max_profit

# Algorithm explanation:
# 1. For each price, we either:
#    - Update minimum price seen (enabling higher future profits)
#    - Calculate profit using current price and minimum seen
# 
# 2. Example: [7,1,5,3,6,4]
#    price=7: min_price=7, max_profit=0
#    price=1: min_price=1, max_profit=0
#    price=5: min_price=1, max_profit=4 (5-1)
#    price=3: min_price=1, max_profit=4
#    price=6: min_price=1, max_profit=5 (6-1)
#    price=4: min_price=1, max_profit=5
#
# 3. Edge cases handled:
#    - Decreasing prices -> returns 0
#    - Single price -> returns 0
#    - Empty array -> returns 0

# Test cases:
# [7,1,5,3,6,4] -> 5
# [7,6,4,3,1] -> 0
# [] -> 0