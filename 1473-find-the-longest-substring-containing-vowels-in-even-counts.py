# # 1473 - Find the Longest Substring Containing Vowels in Even Counts
#
# Difficulty: Medium
#
# Given the string s, return the size of the longest substring containing each
# vowel an even number of times. That is, 'a', 'e', 'i', 'o', and 'u' must appear
# an even number of times.
#
#
# Example 1:
#
#
# Input: s = "eleetminicoworoep" Output: 13 Explanation: The longest substring is
# "leetminicowor" which contains two each of the vowels: e, i and o and zero of
# the vowels: a and u.
#
#
# Example 2:
#
#
# Input: s = "leetcodeisgreat" Output: 5 Explanation: The longest substring is
# "leetc" which contains two e's.
#
#
# Example 3:
#
#
# Input: s = "bcbcbc" Output: 6 Explanation: In this case, the given string
# "bcbcbc" is the longest because all vowels: a, e, i, o and u appear zero times.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 5 x 10^5 s contains only lowercase English letters.
#

class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        # Map vowels to bit positions
        vowels = {
            'a': 0,  # First bit position
            'e': 1,  # Second bit position
            'i': 2,  # Third bit position
            'o': 3,  # Fourth bit position
            'u': 4   # Fifth bit position
        }
        
        max_length = 0

        # seen map tracks:
        # - Key: bitmask representing vowel state
        # - Value: earliest index with this state
        seen = {0: -1} # Initialize with state 0b00000 at position -1 
                       # beacasue index starts at 0 so if entire string is used the -1
                       # adds up with the last index to add give the real len of s
                       # example: 'aaxzee' len = 5 - (-1) = 6

        # This bitmask tracks which vowel has even count and which has odd count
        current_state = 0 # 0 --> 0b00000
        # example: if the count of 'a' is odd and rest is even the mask is 0b00001
        #          if the count of 'e' is odd and rest is even the mask is 0b00010
        #          if the count of 'u' and 'a' is odd and rest is even the mask is 0b10001 

        # We need both index and char
        for index, char in enumerate(s):

            if char in vowels:
                
                # Left shift by 1 aligns the bit position and XOR flips the bit 0 <--> 1
                current_state ^= (1 << vowels[char])
                # Example with vowel 'e' where vowel_bits['e'] = 1

                # 1. Get bit position
                # vowel_bits['e'] = 1

                # 2. Left shift (1 << 1)
                # 1 in binary:    0b00001
                # After shift:    0b00010

                # 3. XOR operation (^=)
                # If current_state = 0b00000:
                #   0b00000 ^ 0b00010 = 0b00010 (adds e)
                # If current_state = 0b00010:
                #   0b00010 ^ 0b00010 = 0b00000 (removes e)
            

            if current_state in seen:
                # If we see state 0b00000 again at i=3
                # and we saw it first at seen[0b00000]=-1
                # Then all vowels between -1 and 3 are even
                curr_length = index - seen[current_state]  # 3-(-1) = 4
                
                # Update max_length if current length is larger
                max_length = max(max_length, curr_length)

                # Example string: "leetcode"
                # At position i=3:
                # current_state = 0b00000 (all vowels even)
                # seen = {0: -1, 2: 1}  # State->Position mapping
                        
            # Otherwise, just add the new current_state (bitmask)
            # with the corresponding index position to the 'seen' hashmap
            else:
                seen[current_state] = index
        
        # Return the maxaximum length found
        return max_length