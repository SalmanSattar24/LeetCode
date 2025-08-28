# # 2059 - Unique Length-3 Palindromic Subsequences
#
# Difficulty: Medium
#
# Given a string s, return the number of unique palindromes of length three that
# are a subsequence of s.
#
# Note that even if there are multiple ways to obtain the same subsequence, it is
# still only counted once.
#
# A palindrome is a string that reads the same forwards and backwards.
#
# A subsequence of a string is a new string generated from the original string
# with some characters (can be none) deleted without changing the relative order
# of the remaining characters.
#
#
# For example, "ace" is a subsequence of "abcde".
#
#
#
# Example 1:
#
#
# Input: s = "aabca" Output: 3 Explanation: The 3 palindromic subsequences of
# length 3 are:
# - "aba" (subsequence of "aabca")
# - "aaa" (subsequence of "aabca")
# - "aca" (subsequence of "aabca")
#
#
# Example 2:
#
#
# Input: s = "adc" Output: 0 Explanation: There are no palindromic subsequences of
# length 3 in "adc".
#
#
# Example 3:
#
#
# Input: s = "bbcbaba" Output: 4 Explanation: The 4 palindromic subsequences of
# length 3 are:
# - "bbb" (subsequence of "bbcbaba")
# - "bcb" (subsequence of "bbcbaba")
# - "bab" (subsequence of "bbcbaba")
# - "aba" (subsequence of "bbcbaba")
#
#
#
# Constraints:
#
#
# 3 <= s.length <= 105 s consists of only lowercase English letters.
#

class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        """
        Counts the number of unique palindromic subsequences of length 3 in the given string.
        A palindrome reads the same forward and backward.
        """

        # Step 1: Extract unique letters from the string
        # This ensures we only check each character once as a potential outer character of a palindrome.
        letters = set(s)

        # Step 2: Initialize a counter for unique palindromes
        palindromes = 0

        # Step 3: Iterate through each unique letter in the string
        for letter in letters:
            # Find the first and last occurrence of the letter in the string
            left, right = s.index(letter), s.rindex(letter)

            # Step 4: If the letter appears at least twice, check characters between them
            if right - left > 1:
                # Create a set to store unique characters between left and right occurrences
                letters_in_between = set()

                # Step 5: Iterate through characters between left and right
                for i in range(left + 1, right):
                    letters_in_between.add(s[i])  # Add unique characters to the set

                # Step 6: The number of unique characters in between determines unique palindromes
                palindromes += len(letters_in_between)

        # Step 7: Return the total count of unique palindromic subsequences
        return palindromes
