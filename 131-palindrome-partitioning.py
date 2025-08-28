# # 131 - Palindrome Partitioning
#
# Difficulty: Medium
#
# Given a string s, partition s such that every substring of the partition is a
# palindrome. Return all possible palindrome partitioning of s.
#
#
# Example 1: Input: s = "aab" Output: [["a","a","b"],["aa","b"]] Example 2: Input:
# s = "a" Output: [["a"]]
#
#
# Constraints:
#
#
# 1 <= s.length <= 16 s contains only lowercase English letters.
#

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        current_partition = []

        def isPalindrome(string, start, end):
            return string[start : end + 1] == string[start : end + 1][::-1]

        def backtrack(start):
            if start == len(s):
                res.append(current_partition.copy())
                return
            
            for end in range(start, len(s)):
                if isPalindrome(s, start, end):
                    current_partition.append(s[start : end + 1])
                    backtrack(end + 1)
                    current_partition.pop()
        
        backtrack(0)
        return res