# # 28 - Find the Index of the First Occurrence in a String
#
# Difficulty: Easy
#
# Given two strings needle and haystack, return the index of the first occurrence
# of needle in haystack, or -1 if needle is not part of haystack.
#
#
# Example 1:
#
#
# Input: haystack = "sadbutsad", needle = "sad" Output: 0 Explanation: "sad"
# occurs at index 0 and 6. The first occurrence is at index 0, so we return 0.
#
#
# Example 2:
#
#
# Input: haystack = "leetcode", needle = "leeto" Output: -1 Explanation: "leeto"
# did not occur in "leetcode", so we return -1.
#
#
#
# Constraints:
#
#
# 1 <= haystack.length, needle.length <= 104 haystack and needle consist of only
# lowercase English characters.
#

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:  # Handle the case where needle is an empty string
            return 0

        l = 0
        while l <= len(haystack) - len(needle):  # Corrected loop condition
            if haystack[l] == needle[0]:  # If the first character matches
                for i in range(1, len(needle)):
                    if needle[i] != haystack[l + i]:  # Mismatch found
                        break
                else:
                    # All characters matched, return the start index
                    return l
            l += 1  # Move to the next start position in haystack

        return -1  # If no match found, return -1

