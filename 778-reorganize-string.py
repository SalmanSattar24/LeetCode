# # 778 - Reorganize String
#
# Difficulty: Medium
#
# Given a string s, rearrange the characters of s so that any two adjacent
# characters are not the same.
#
# Return any possible rearrangement of s or return "" if not possible.
#
#
# Example 1: Input: s = "aab" Output: "aba" Example 2: Input: s = "aaab" Output:
# ""
#
#
# Constraints:
#
#
# 1 <= s.length <= 500 s consists of lowercase English letters.
#

class Solution:
    def reorganizeString(self, s: str) -> str:
        # Initialize an empty min heap (we'll use negative frequencies to make it a max heap)
        heap = []

        # Count frequency of each character in input string
        # Counter gives us a dictionary with char:frequency pairs
        counter = Counter(s)
        
        # Convert counter items to heap entries
        # Store as (-frequency, char) to create max heap effect
        # Most frequent chars will be at top of heap
        for char, freq in counter.items():
            heappush(heap, (-freq, char))
        
        # Initialize result array to store reorganized string
        res = []

        # Process characters until heap is empty
        while heap:
            # Get most frequent character (top of heap)
            freq, char = heappop(heap)
            # Convert frequency back to positive
            freq = -freq

            # Two cases where we can add current char:
            # 1. Result array is empty (first character)
            # 2. Current char is different from last char in result
            if (not res) or (res and res[-1] != char):
                # Add current char to result
                res.append(char)
                # Decrement its frequency
                freq -= 1
            
            # If current char same as last char and we have other chars available
            elif res[-1] == char and len(heap) > 0:
                # Get second most frequent char
                second_freq, second_char = heappop(heap)
                # Convert frequency back to positive
                second_freq = -second_freq

                # Add second char to result
                res.append(second_char)
                # Decrement its frequency
                second_freq -= 1

                # If second char has remaining frequency, push back to heap
                if second_freq > 0:
                    heappush(heap, (-second_freq, second_char))
            
            # If we can't add current char and no other chars available
            # This means we can't reorganize the string
            else:
                return ""
            
            # If current char has remaining frequency, push back to heap
            if freq > 0:
                heappush(heap, (-freq, char))

        # Join characters in result array to form final string
        return ''.join(res)