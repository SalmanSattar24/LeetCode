# # 5 - Longest Palindromic Substring
#
# Difficulty: Medium
#
# Given a string s, return the longest palindromic substring in s.
#
#
# Example 1:
#
#
# Input: s = "babad" Output: "bab" Explanation: "aba" is also a valid answer.
#
#
# Example 2:
#
#
# Input: s = "cbbd" Output: "bb"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 1000 s consist of only digits and English letters.
#

class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        def expandFromCenter(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            
            return s[l + 1 : r]

        res = ""
        for i in range(len(s)):
            # case 1: if the substring is odd
            odd_sub = expandFromCenter(i, i)
            res = max(res, odd_sub, key=len)

            # case 2: if the substring is even
            even_sub = expandFromCenter(i, i + 1)
            res = max(res, even_sub, key=len)

        return res