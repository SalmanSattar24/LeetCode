# # 322 - Coin Change
#
# Difficulty: Medium
#
# You are given an integer array coins representing coins of different
# denominations and an integer amount representing a total amount of money.
#
# Return the fewest number of coins that you need to make up that amount. If that
# amount of money cannot be made up by any combination of the coins, return -1.
#
# You may assume that you have an infinite number of each kind of coin.
#
#
# Example 1:
#
#
# Input: coins = [1,2,5], amount = 11 Output: 3 Explanation: 11 = 5 + 5 + 1
#
#
# Example 2:
#
#
# Input: coins = [2], amount = 3 Output: -1
#
#
# Example 3:
#
#
# Input: coins = [1], amount = 0 Output: 0
#
#
#
# Constraints:
#
#
# 1 <= coins.length <= 12 1 <= coins[i] <= 231 - 1 0 <= amount <= 104
#

from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        Calculates the minimum number of coins needed to make up the given amount.

        Args:
            coins (List[int]): A list of available coin denominations.
            amount (int): The target amount to make.

        Returns:
            int: The minimum number of coins required, or -1 if the amount cannot be made.
        """
        # 'memo' is a dictionary used for memoization to store the results of subproblems.
        # The keys of 'memo' will be the remaining amount, and the values will be the
        # minimum number of coins needed to make that remaining amount.
        memo = {}

        def backtrack(remining_amount: int) -> int:
            """
            Recursive function with memoization to find the minimum number of coins
            needed to make up the 'remining_amount'.

            Args:
                remining_amount (int): The amount still needed to be formed.

            Returns:
                int: The minimum number of coins needed for 'remining_amount',
                     or infinity if it cannot be formed.
            """
            # Base case 1: If the remaining amount is 0, it means we have successfully
            # made up the original amount, and the number of additional coins needed is 0.
            if remining_amount == 0:
                return 0

            # Base case 2: If the remaining amount becomes negative, it means we have
            # overshot the target amount using the current combination of coins. This path
            # is not valid, so we return infinity to indicate that.
            if remining_amount < 0:
                return float('inf')

            # Memoization check: If the result for the current 'remining_amount' is already
            # present in the 'memo' dictionary, it means we have already computed the
            # minimum number of coins for this subproblem. We can directly return the
            # stored result to avoid redundant calculations.
            if remining_amount in memo:
                return memo[remining_amount]

            # Initialize 'min_coins' to infinity. This variable will store the minimum number
            # of coins found so far to make up the 'remining_amount'.
            min_coins = float('inf')

            # Iterate through each available coin denomination in the 'coins' list.
            for coin in coins:
                # For each 'coin', we try to use it to reduce the 'remining_amount'.
                # We recursively call the 'backtrack' function with the new remaining amount
                # ('remining_amount - coin'). 'result' will store the minimum number of coins
                # needed to make up the 'remining_amount - coin'.
                result = backtrack(remining_amount - coin)

                # If 'result' is not infinity, it means that it's possible to make up the
                # remaining amount after using the current 'coin'. In this case, we consider
                # using the current 'coin' (which adds 1 to the count) and add it to the
                # minimum number of coins needed for the remaining amount ('result').
                # We then update 'min_coins' if this new count is smaller than the current minimum.
                if result != float('inf'):
                    min_coins = min(min_coins, 1 + result)

            # Store the calculated 'min_coins' for the current 'remining_amount' in the
            # 'memo' dictionary before returning it. This ensures that if we encounter
            # the same 'remining_amount' again, we can directly retrieve the result.
            memo[remining_amount] = min_coins

            # Return the minimum number of coins needed to make up the 'remining_amount'.
            return min_coins

        # Call the 'backtrack' function with the initial 'amount' to start the process
        # of finding the minimum number of coins. 'result' will store the final answer.
        result = backtrack(amount)

        # If 'result' is still infinity after the backtracking, it means that it's not
        # possible to make up the target 'amount' using the given 'coins'. In this case,
        # we return -1 as specified by the problem.
        if result != float('inf'):
            return result
        # Otherwise, if 'result' is a finite number, it represents the minimum number of coins needed.
        return -1