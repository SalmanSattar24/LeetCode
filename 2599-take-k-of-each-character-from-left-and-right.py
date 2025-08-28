# # 2599 - Take K of Each Character From Left and Right
#
# Difficulty: Medium
#
# You are given a string s consisting of the characters 'a', 'b', and 'c' and a
# non-negative integer k. Each minute, you may take either the leftmost character
# of s, or the rightmost character of s.
#
# Return the minimum number of minutes needed for you to take at least k of each
# character, or return -1 if it is not possible to take k of each character.
#
#
# Example 1:
#
#
# Input: s = "aabaaaacaabc", k = 2 Output: 8 Explanation: Take three characters
# from the left of s. You now have two 'a' characters, and one 'b' character. Take
# five characters from the right of s. You now have four 'a' characters, two 'b'
# characters, and two 'c' characters. A total of 3 + 5 = 8 minutes is needed. It
# can be proven that 8 is the minimum number of minutes needed.
#
#
# Example 2:
#
#
# Input: s = "a", k = 1 Output: -1 Explanation: It is not possible to take one 'b'
# or 'c' so return -1.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s consists of only the letters 'a', 'b', and 'c'. 0 <= k <=
# s.length
#

class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        
        # setup char map
        char_map = {'a' : 0, 'b' : 0, 'c' : 0}
        N = len(s)

        # fill up the char_map will all the chars in the str
        for char in s:
            char_map[char] += 1
        
        if min(char_map.values()) < k:
            return -1
        
        print(char_map)
        # innitialize pointer
        l, r = 0, 0
        res = float('inf')

        # Now move the sliding windows 
        for r in range(N):
            # update the char_map as you move the window
            char_map[s[r]] -= 1

            # if num of chars for any of a-c goes down move the left ptr
            while min(char_map.values()) < k:
                # add the char at s[l] back to the map
                char_map[s[l]] += 1
                l += 1
            
            # recalculate the min
            res = min(res, N - (r - l + 1))
        
        return res

         