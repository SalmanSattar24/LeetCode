# # 2300 - Construct String With Repeat Limit
#
# Difficulty: Medium
#
# You are given a string s and an integer repeatLimit. Construct a new string
# repeatLimitedString using the characters of s such that no letter appears more
# than repeatLimit times in a row. You do not have to use all characters from s.
#
# Return the lexicographically largest repeatLimitedString possible.
#
# A string a is lexicographically larger than a string b if in the first position
# where a and b differ, string a has a letter that appears later in the alphabet
# than the corresponding letter in b. If the first min(a.length, b.length)
# characters do not differ, then the longer string is the lexicographically larger
# one.
#
#
# Example 1:
#
#
# Input: s = "cczazcc", repeatLimit = 3 Output: "zzcccac" Explanation: We use all
# of the characters from s to construct the repeatLimitedString "zzcccac". The
# letter 'a' appears at most 1 time in a row. The letter 'c' appears at most 3
# times in a row. The letter 'z' appears at most 2 times in a row. Hence, no
# letter appears more than repeatLimit times in a row and the string is a valid
# repeatLimitedString. The string is the lexicographically largest
# repeatLimitedString possible so we return "zzcccac". Note that the string
# "zzcccca" is lexicographically larger but the letter 'c' appears more than 3
# times in a row, so it is not a valid repeatLimitedString.
#
#
# Example 2:
#
#
# Input: s = "aababab", repeatLimit = 2 Output: "bbabaa" Explanation: We use only
# some of the characters from s to construct the repeatLimitedString "bbabaa". The
# letter 'a' appears at most 2 times in a row. The letter 'b' appears at most 2
# times in a row. Hence, no letter appears more than repeatLimit times in a row
# and the string is a valid repeatLimitedString. The string is the
# lexicographically largest repeatLimitedString possible so we return "bbabaa".
# Note that the string "bbabaaa" is lexicographically larger but the letter 'a'
# appears more than 2 times in a row, so it is not a valid repeatLimitedString.
#
#
#
# Constraints:
#
#
# 1 <= repeatLimit <= s.length <= 105 s consists of lowercase English letters.
#

class Solution:
    def repeatLimitedString(self, s: str, repeatLimit: int) -> str:
        # Create a max heap of tuples (-ASCII value, frequency) for each character
        # Using negative ASCII value because heapq implements min heap
        # Counter(s) creates dictionary of character frequencies
        heap = [(-ord(c), freq) for c, freq in Counter(s).items()]
        heapify(heap)

        res = []  # List to store result characters

        while heap:
            # Get character with largest ASCII value (most lexicographically large)
            ascii_val_neg, freq = heappop(heap)
            char = chr(-ascii_val_neg)  # Convert ASCII value back to character

            # Determine how many instances of current char we can use
            # Limited by either repeatLimit or available frequency
            use = min(repeatLimit, freq)

            # Add 'use' number of current character to result
            res.append(char * use)

            # If we still have more of current char than repeatLimit allows
            # AND we have other characters available
            if freq > repeatLimit and heap:
                # Get next largest character
                next_ascii_neg, next_freq = heappop(heap)
                # Add one instance of next char as separator
                res.append(chr(-next_ascii_neg))

                # If we have more of next char, push it back to heap
                if next_freq > 1:
                    heappush(heap, (next_ascii_neg, next_freq - 1))
                
                # Push remaining current char back to heap
                heappush(heap, (ascii_val_neg, freq - use))

        # Convert result list to string and return
        return ''.join(res)