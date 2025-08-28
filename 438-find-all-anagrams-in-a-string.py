# # 438 - Find All Anagrams in a String
#
# Difficulty: Medium
#
# Given two strings s and p, return an array of all the start indices of p's
# anagrams in s. You may return the answer in any order.
#
#
# Example 1:
#
#
# Input: s = "cbaebabacd", p = "abc" Output: [0,6] Explanation: The substring with
# start index = 0 is "cba", which is an anagram of "abc". The substring with start
# index = 6 is "bac", which is an anagram of "abc".
#
#
# Example 2:
#
#
# Input: s = "abab", p = "ab" Output: [0,1,2] Explanation: The substring with
# start index = 0 is "ab", which is an anagram of "ab". The substring with start
# index = 1 is "ba", which is an anagram of "ab". The substring with start index =
# 2 is "ab", which is an anagram of "ab".
#
#
#
# Constraints:
#
#
# 1 <= s.length, p.length <= 3 * 104 s and p consist of lowercase English letters.
#

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        p_len = len(p)
        p_counter = Counter(p)
        window_counter = Counter()
        res = []

        for i in range(len(s)):
            # Add one character from the right to the window
            window_counter[s[i]] += 1

            # Remove one character from the left of the window if it exceeds the size of p
            if i >= p_len:
                tail_char = s[i - p_len]

                if window_counter[tail_char] == 1:
                    del window_counter[tail_char]
                else:
                    window_counter[tail_char] -= 1
            
            # Compare window counter with p counter
            if window_counter == p_counter:
                res.append(i - p_len + 1)

        return res