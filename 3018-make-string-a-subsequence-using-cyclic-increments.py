# # 3018 - Make String a Subsequence Using Cyclic Increments
#
# Difficulty: Medium
#
# You are given two 0-indexed strings str1 and str2.
#
# In an operation, you select a set of indices in str1, and for each index i in
# the set, increment str1[i] to the next character cyclically. That is 'a' becomes
# 'b', 'b' becomes 'c', and so on, and 'z' becomes 'a'.
#
# Return true if it is possible to make str2 a subsequence of str1 by performing
# the operation at most once, and false otherwise.
#
# Note: A subsequence of a string is a new string that is formed from the original
# string by deleting some (possibly none) of the characters without disturbing the
# relative positions of the remaining characters.
#
#
# Example 1:
#
#
# Input: str1 = "abc", str2 = "ad" Output: true Explanation: Select index 2 in
# str1. Increment str1[2] to become 'd'. Hence, str1 becomes "abd" and str2 is now
# a subsequence. Therefore, true is returned.
#
# Example 2:
#
#
# Input: str1 = "zc", str2 = "ad" Output: true Explanation: Select indices 0 and 1
# in str1. Increment str1[0] to become 'a'. Increment str1[1] to become 'd'.
# Hence, str1 becomes "ad" and str2 is now a subsequence. Therefore, true is
# returned.
#
# Example 3:
#
#
# Input: str1 = "ab", str2 = "d" Output: false Explanation: In this example, it
# can be shown that it is impossible to make str2 a subsequence of str1 using the
# operation at most once. Therefore, false is returned.
#
#
# Constraints:
#
#
# 1 <= str1.length <= 105 1 <= str2.length <= 105 str1 and str2 consist of only
# lowercase English letters.
#

class Solution:
    def canMakeSubsequence(self, str1: str, str2: str) -> bool:
        # Get lengths of both strings
        L1, L2 = len(str1), len(str2)

        # If str2 is longer than str1, it can't be a subsequence
        if L2 > L1:
            return False

        # Initialize two pointers for both strings
        i, j = 0, 0

        while i < L1 and j < L2:
            if j == L2: return True  # Early exit if we found all chars

            # Calculate the next character in sequence
            # For example: 'a' -> 'b', 'b' -> 'c', etc.
            # Handle special case: 'z' cycles to 'a'
            # Convert char to ASCII, increment by 1, convert back to char
            next_char = str1[i]
            next_char = 'a' if next_char == 'z' else chr(ord(next_char) + 1)

            # If current char in str1 matches str2's char
            # OR if the next char in sequence matches str2's char
            if str1[i] == str2[j] or next_char == str2[j]:
                i += 1  # Move to next char in str1
                j += 1  # Move to next char in str2
            
            else:
                i += 1  # Skip current char in str1 if no match
        
        # If we haven't processed all chars in str2, return False
        # Otherwise, we found all chars of str2 in str1
        return j == L2