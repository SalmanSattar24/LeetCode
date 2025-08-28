# # 32 - Longest Valid Parentheses
#
# Difficulty: Hard
#
# Given a string containing just the characters '(' and ')', return the length of
# the longest valid (well-formed) parentheses substring.
#
#
# Example 1:
#
#
# Input: s = "(()" Output: 2 Explanation: The longest valid parentheses substring
# is "()".
#
#
# Example 2:
#
#
# Input: s = ")()())" Output: 4 Explanation: The longest valid parentheses
# substring is "()()".
#
#
# Example 3:
#
#
# Input: s = "" Output: 0
#
#
#
# Constraints:
#
#
# 0 <= s.length <= 3 * 104 s[i] is '(', or ')'.
#

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        
        # Initialize counters:
        # - `opening`: Count of '(' encountered
        # - `closing`: Count of ')' encountered
        # - `max_len`: Stores the maximum length of a valid parentheses substring found
        opening, closing, max_len = 0, 0, 0

        # First pass: Left to right scan
        for char in s:
            if char == '(':
                opening += 1  # Increment opening counter when '(' is encountered
            else:
                closing += 1  # Increment closing counter when ')' is encountered
            
            # If counts are equal, we have a valid substring
            if opening == closing:
                max_len = max(max_len, closing * 2)
            
            # More ')' than '(' means an invalid substring, reset counters
            if closing > opening:
                opening = closing = 0

        # Reset counters before the second pass
        opening = closing = 0

        # Second pass: Right to left scan (to handle cases where excess '(' were left unpaired)
        for char in reversed(s):
            if char == ')':
                closing += 1  # Increment closing counter when ')' is encountered
            else:
                opening += 1  # Increment opening counter when '(' is encountered
            
            # If counts are equal, we have a valid substring
            if opening == closing:
                max_len = max(max_len, opening * 2)
            
            # More '(' than ')' means an invalid substring, reset counters
            if opening > closing:
                opening = closing = 0

        # Return the length of the longest valid parentheses substring
        return max_len

        """
        Time Complexity: O(n)
        - We traverse the string twice (left-to-right and right-to-left), making this a linear-time solution.
        
        Space Complexity: O(1)
        - No extra space is used apart from a few integer variables (`opening`, `closing`, `max_len`).
        
        Notes on Approach:
        - The two-pass approach ensures we account for invalid excess parentheses efficiently.
        - The left-to-right pass ensures valid sequences where ')' is encountered at correct positions.
        - The right-to-left pass helps handle cases where excessive '(' were left unpaired.
        - This solution avoids using stacks or DP arrays, optimizing both time and space usage.
        """

