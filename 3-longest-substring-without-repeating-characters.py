# # 3 - Longest Substring Without Repeating Characters
#
# Difficulty: Medium
#
# Given a string s, find the length of the longest substring without duplicate
# characters.
#
#
# Example 1:
#
#
# Input: s = "abcabcbb" Output: 3 Explanation: The answer is "abc", with the
# length of 3.
#
#
# Example 2:
#
#
# Input: s = "bbbbb" Output: 1 Explanation: The answer is "b", with the length of
# 1.
#
#
# Example 3:
#
#
# Input: s = "pwwkew" Output: 3 Explanation: The answer is "wke", with the length
# of 3. Notice that the answer must be a substring, "pwke" is a subsequence and
# not a substring.
#
#
#
# Constraints:
#
#
# 0 <= s.length <= 5 * 104 s consists of English letters, digits, symbols and
# spaces.
#

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Set to track unique characters in current window
        char_set = set()
        
        # Track maximum length found
        length = 0
        
        # Left pointer of sliding window
        left = 0
        
        # Right pointer moves through string
        for right in range(len(s)):
            # If current char is duplicate, contract window from left
            while s[right] in char_set:
                char_set.remove(s[left])  # Remove leftmost char
                left += 1                 # Shrink window
            
            # Add current char to window
            char_set.add(s[right])
            
            # Update max length if current window is longer
            length = max(length, right - left + 1)
        
        return length

'''
s = "abcabcbb"

Initial: char_set = {}, left = 0, right = 0
1. right = 0: add 'a' -> {a}, length = 1
2. right = 1: add 'b' -> {a,b}, length = 2
3. right = 2: add 'c' -> {a,b,c}, length = 3
4. right = 3: 'a' exists 
   - remove 'a', left++ 
   - add new 'a' -> {b,c,a}, length = 3
5. Continue...

Final length = 3 ("abc")
'''