# # 279 - Perfect Squares
#
# Difficulty: Medium
#
# Given an integer n, return the least number of perfect square numbers that sum
# to n.
#
# A perfect square is an integer that is the square of an integer; in other words,
# it is the product of some integer with itself. For example, 1, 4, 9, and 16 are
# perfect squares while 3 and 11 are not.
#
#
# Example 1:
#
#
# Input: n = 12 Output: 3 Explanation: 12 = 4 + 4 + 4.
#
#
# Example 2:
#
#
# Input: n = 13 Output: 2 Explanation: 13 = 4 + 9.
#
#
#
# Constraints:
#
#
# 1 <= n <= 104
#

class Solution:
    def numSquares(self, n: int) -> int:
        # edge cases
        if n == 1:
            return 1
        elif n == 0:
            return 0

        # create array of perfect squares
        perfect_squares = []
        for i in range(1, n):
            if i**2 <= n:
                perfect_squares.append(i**2)
        
        # print(perfect_squares)

        # create dp to store min number of perfect squares 
        # that adds up to numbers from 1-n
        dp = [n + 1] * (n + 1)
        dp[0] = 0
        
        # for each number find the min number of perfect squares needed
        for num in range(1, n + 1):
            for sq in perfect_squares:
                if num - sq >= 0:
                    dp[num] = min(dp[num], 1 + dp[num - sq])
        
        # print(dp)
        return dp[-1]