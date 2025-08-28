# # 72 - Edit Distance
#
# Difficulty: Medium
#
# Given two strings word1 and word2, return the minimum number of operations
# required to convert word1 to word2.
#
# You have the following three operations permitted on a word:
#
#
# Insert a character Delete a character Replace a character
#
#
#
# Example 1:
#
#
# Input: word1 = "horse", word2 = "ros" Output: 3 Explanation: horse -> rorse
# (replace 'h' with 'r') rorse -> rose (remove 'r') rose -> ros (remove 'e')
#
#
# Example 2:
#
#
# Input: word1 = "intention", word2 = "execution" Output: 5 Explanation: intention
# -> inention (remove 't') inention -> enention (replace 'i' with 'e') enention ->
# exention (replace 'n' with 'x') exention -> exection (replace 'n' with 'c')
# exection -> execution (insert 'u')
#
#
#
# Constraints:
#
#
# 0 <= word1.length, word2.length <= 500 word1 and word2 consist of lowercase
# English letters.
#

class Solution:
    def printDP(self, dp, w1, w2):
        print(" ", end = "  ")
        for w in w1:
            print(w, end = "  ")
        print()

        for i in range(len(dp) - 1):
            print(w2[i], dp[i])
        print(" ", dp[len(dp) - 1])

    def minDistance(self, word1: str, word2: str) -> int:
        l1, l2 = len(word1), len(word2)
        dp = [[0] * (l1 + 1) for _ in range(l2 + 1)]

        # max (l2 - matched) ops needed to be perfomed if w1 is empty 
        for r in range(l2 + 1):
            dp[r][l1] = l2 - r
        # max (l1 - matched) ops needed to be perfomed if w2 is empty
        for c in range(l1 + 1):
            dp[l2][c] = l1 - c
        
        # Go thought the entire array and fill in vals
        for row in range(l2 - 1, -1, -1):
            for col in range(l1 - 1, -1, -1):
                if word1[col] == word2[row]:
                    # just copy the value diagonally down, 
                    # which stores the no. of ops needed to match upto the current char pairs,
                    # beacause no additional ops are needed
                    dp[row][col] = dp[row + 1][col + 1]
                else:
                    # value here = 1 + min(          insert,           delete,              replace)
                    dp[row][col] = 1 + min(dp[row + 1][col], dp[row][col + 1], dp[row + 1][col + 1])
                    # +1 because if the chars in w1 and w2 don't match one of the 3 ops is performed 

        # self.printDP(dp, word1, word2)
        return dp[0][0]