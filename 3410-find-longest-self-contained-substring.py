# # 3410 - Find Longest Self-Contained Substring
#
# Difficulty: Hard
#
# Given a string s, your task is to find the length of the longest self-contained
# substring of s.
#
# A substring t of a string s is called self-contained if t != s and for every
# character in t, it doesn't exist in the rest of s.
#
# Return the length of the longest self-contained substring of s if it exists,
# otherwise, return -1.
#
#
# Example 1:
#
#
# Input: s = "abba"
#
# Output: 2
#
# Explanation: Let's check the substring "bb". You can see that no other "b" is
# outside of this substring. Hence the answer is 2.
#
#
# Example 2:
#
#
# Input: s = "abab"
#
# Output: -1
#
# Explanation: Every substring we choose does not satisfy the described property
# (there is some character which is inside and outside of that substring). So the
# answer would be -1.
#
#
# Example 3:
#
#
# Input: s = "abacd"
#
# Output: 4
#
# Explanation: Let's check the substring "abac". There is only one character
# outside of this substring and that is "d". There is no "d" inside the chosen
# substring, so it satisfies the condition and the answer is 4.
#
#
#
# Constraints:
#
#
# 2 <= s.length <= 5 * 104 s consists only of lowercase English letters.
#

from collections import Counter

class Solution:
    def maxSubstringLength(self, s: str) -> int:
        """
        Calculates the length of the longest "self-contained" substring.

        A substring is self-contained if:
        1. It is not equal to the entire original string.
        2. All occurrences of every character within the substring are located
           entirely inside that substring (i.e., not in the parts of the
           original string that come before or after it).

        The algorithm iterates through every possible starting position and expands a
        window to find the longest valid substring from that start point.
        """

        # --- Step 1: Initialization and Pre-computation ---

        # This set will keep track of all characters encountered in the prefix of the
        # string, i.e., all characters at indices less than the current 'start'.
        # Its purpose is to quickly invalidate a substring if it contains a
        # character that has already appeared before the substring started.
        chars_behind_start = set()

        # Pre-calculates the frequency of every character in the entire string 's'.
        # This is an efficient O(N) operation that saves us from recounting later.
        chars_count = Counter(s)

        # Cache the length of the string for easy access.
        N = len(s)
        # Initialize the result to -1. This is the value to return if no
        # valid self-contained substring is found.
        res = -1

        # --- Step 2: Main Loop - Iterate Through All Possible Start Positions ---

        # This outer loop establishes the starting character for every potential substring.
        # 'start' will go from 0 up to N-1.
        for start in range(N):

            # --- Optimization: Early Exit ---
            # 'N - start' is the length of the longest possible substring that can
            # be formed from this point forward (i.e., s[start:]).
            # If our best result so far ('res') is already longer than or equal to
            # this maximum possible length, there's no way to find a better answer.
            # We can safely break the loop and stop searching.
            if res >= N - start:
                break
            
            # This dictionary is the core of the logic for each 'start' position.
            # It's reset for every new 'start'.
            # Its goal is to act as a "countdown map". For each character type inside
            # our current window (s[start...end]), it tracks how many instances of
            # that character still exist elsewhere in the string.
            # The name 'chars_beyond_end' is slightly misleading; it's more of a
            # "required character countdown".
            chars_beyond_end = {}
            
            # --- Step 3: Inner Loop - Expand the Window from 'start' ---

            # This inner loop expands a "window" from the current 'start' index.
            # 'end' marks the right edge of our candidate substring s[start...end].
            for end in range(start, N):

                letter = s[end]

                # --- Validation Check 1: Prefix Check ---
                # If the current letter has been seen before our 'start' index, then
                # this substring s[start...end] cannot be self-contained by definition.
                # There's no point in expanding this window further, so we break
                # out of the inner loop and move to the next 'start'.
                if letter in chars_behind_start:
                    break
                
                # --- Countdown Logic: Update the 'chars_beyond_end' map ---
                
                # This block is entered the first time we see a 'letter' within
                # the current window s[start...end].
                if letter not in chars_beyond_end:
                    
                    # We only need to track characters that appear more than once globally.
                    # If a character appears only once, it can't have leftovers elsewhere.
                    if chars_count[letter] > 1:  
                        # Initialize the countdown: total count minus the one we just found.
                        chars_beyond_end[letter] = chars_count[letter] - 1
                
                # This block is entered if we've already seen this 'letter' type
                # within our current s[start...end] window.
                else:
                    # Decrement the countdown for this character.
                    chars_beyond_end[letter] -= 1
                    
                    # If a character's countdown reaches zero, it means we have found
                    # all of its global occurrences within our current window.
                    # We can remove it from the map to keep it clean.
                    if chars_beyond_end[letter] == 0:
                        del chars_beyond_end[letter]
                        
                # --- Validation Check 2: The "Self-Contained" Condition ---
                # This check is performed after every single character is processed.
                
                # Condition 1: `len(chars_beyond_end) == 0`
                # This is true if, for EVERY character type in our current window s[start...end],
                # its countdown has reached zero. This means all of their global occurrences
                # are contained within this window.
                #
                # Condition 2: `(end - start + 1) != N`
                # This enforces the rule that the substring cannot be the entire string.
                if len(chars_beyond_end) == 0 and (end - start + 1) != N:
                    # If both conditions are met, we have a valid self-contained substring.
                    # Update our result with the maximum length found so far.
                    res = max(res, end - start + 1)
            
            # --- State Update for Next Outer Loop Iteration ---
            # Before moving to the next 'start' index, we add the current 'start'
            # character to the set of "seen" characters. This prepares the
            # 'chars_behind_start' set for the next iteration.
            chars_behind_start.add(s[start])
            
        return res