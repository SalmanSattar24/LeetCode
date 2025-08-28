# # 205 - Isomorphic Strings
#
# Difficulty: Easy
#
# Given two strings s and t, determine if they are isomorphic.
#
# Two strings s and t are isomorphic if the characters in s can be replaced to get
# t.
#
# All occurrences of a character must be replaced with another character while
# preserving the order of characters. No two characters may map to the same
# character, but a character may map to itself.
#
#
# Example 1:
#
#
# Input: s = "egg", t = "add"
#
# Output: true
#
# Explanation:
#
# The strings s and t can be made identical by:
#
#
# Mapping 'e' to 'a'. Mapping 'g' to 'd'.
#
#
#
# Example 2:
#
#
# Input: s = "foo", t = "bar"
#
# Output: false
#
# Explanation:
#
# The strings s and t can not be made identical as 'o' needs to be mapped to both
# 'a' and 'r'.
#
#
# Example 3:
#
#
# Input: s = "paper", t = "title"
#
# Output: true
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 5 * 104 t.length == s.length s and t consist of any valid ascii
# character.
#

from typing import Dict

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        """
        Check if two strings are isomorphic.
        Time: O(n) where n is length of strings
        Space: O(1) since max possible chars is 256
        """
        # Maps to track character mappings
        s_to_t: Dict[str, str] = {}  # Maps s chars to t chars
        t_to_s: Dict[str, str] = {}  # Maps t chars to s chars

        # Process character pairs simultaneously
        for c1, c2 in zip(s, t):
            # Case 1: New character pair
            if (c1 not in s_to_t and 
                c2 not in t_to_s):
                # Add bidirectional mapping
                s_to_t[c1] = c2
                t_to_s[c2] = c1
            
            # Case 2: Check if mapping is consistent
            elif (s_to_t.get(c1) != c2 or 
                  t_to_s.get(c2) != c1):
                return False
            
        return True

# Test cases:
# "egg", "add" -> True
# "foo", "bar" -> False
# "paper", "title" -> True
# "badc", "baba" -> False