# # 242 - Valid Anagram
#
# Difficulty: Easy
#
# Given two strings s and t, return true if t is an anagram of s, and false
# otherwise.
#
#
# Example 1:
#
#
# Input: s = "anagram", t = "nagaram"
#
# Output: true
#
#
# Example 2:
#
#
# Input: s = "rat", t = "car"
#
# Output: false
#
#
#
# Constraints:
#
#
# 1 <= s.length, t.length <= 5 * 104 s and t consist of lowercase English letters.
#
#
#
# Follow up: What if the inputs contain Unicode characters? How would you adapt
# your solution to such a case?

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # s_counter = Counter(s)
        # t_counter = Counter(t)

        # return s_counter == t_counter

        return Counter(s) == Counter(t)