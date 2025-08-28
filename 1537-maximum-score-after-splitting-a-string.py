# # 1537 - Maximum Score After Splitting a String
#
# Difficulty: Easy
#
# Given a string s of zeros and ones, return the maximum score after splitting the
# string into two non-empty substrings (i.e. left substring and right substring).
#
# The score after splitting a string is the number of zeros in the left substring
# plus the number of ones in the right substring.
#
#
# Example 1:
#
#
# Input: s = "011101" Output: 5 Explanation: All possible ways of splitting s into
# two non-empty substrings are: left = "0" and right = "11101", score = 1 + 4 = 5
# left = "01" and right = "1101", score = 1 + 3 = 4 left = "011" and right =
# "101", score = 1 + 2 = 3 left = "0111" and right = "01", score = 1 + 1 = 2 left
# = "01110" and right = "1", score = 2 + 1 = 3
#
#
# Example 2:
#
#
# Input: s = "00111" Output: 5 Explanation: When left = "00" and right = "111", we
# get the maximum score = 2 + 3 = 5
#
#
# Example 3:
#
#
# Input: s = "1111" Output: 3
#
#
#
# Constraints:
#
#
# 2 <= s.length <= 500 The string s consists of characters '0' and '1' only.
#

from typing import List

class Solution:
    def maxScore(self, s: str) -> int:
        """
        Computes the maximum score after splitting the string into two non-empty substrings.
        The score is defined as the number of zeros in the left substring plus the number of ones in the right substring.
        """

        L = len(s)  # Get the length of the input string
        
        ones = s.count('1')  # Count the total number of '1's in the string
        zeros = 0  # Initialize the count of '0's in the left substring

        max_score = 0  # Stores the maximum score found

        # Iterate through possible split points (excluding the last character)
        for i in range(L - 1):

            # If the current character is '1', decrement the count of ones in the right substring
            if s[i] == '1':
                ones -= 1
            
            # If the current character is '0', increment the count of zeros in the left substring
            else:
                zeros += 1
            
            # Compute the score for the current split and update max_score if it's higher
            max_score = max(max_score, zeros + ones)
        
        return max_score  # Return the maximum score found
