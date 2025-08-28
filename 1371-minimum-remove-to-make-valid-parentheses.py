# # 1371 - Minimum Remove to Make Valid Parentheses
#
# Difficulty: Medium
#
# Given a string s of '(' , ')' and lowercase English characters.
#
# Your task is to remove the minimum number of parentheses ( '(' or ')', in any
# positions ) so that the resulting parentheses string is valid and return any
# valid string.
#
# Formally, a parentheses string is valid if and only if:
#
#
# It is the empty string, contains only lowercase characters, or It can be written
# as AB (A concatenated with B), where A and B are valid strings, or It can be
# written as (A), where A is a valid string.
#
#
#
# Example 1:
#
#
# Input: s = "lee(t(c)o)de)" Output: "lee(t(c)o)de" Explanation: "lee(t(co)de)" ,
# "lee(t(c)ode)" would also be accepted.
#
#
# Example 2:
#
#
# Input: s = "a)b(c)d" Output: "ab(c)d"
#
#
# Example 3:
#
#
# Input: s = "))((" Output: "" Explanation: An empty string is also valid.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s[i] is either '(' , ')', or lowercase English letter.
#

class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        """
        Remove minimum number of parentheses to make string valid
        Time: O(n) for two passes through string
        Space: O(n) for result array
        """
        # Initialize result array and parentheses counter
        result = []              # Store characters for valid string
        open_count = 0          # Track number of unmatched open parentheses
        
        # PASS 1: Left to right scan
        # Handle invalid closing parentheses
        for char in s:
            if char == '(':
                result.append(char)     # Keep opening parenthesis
                open_count += 1         # Increment unmatched count
            
            elif char == ')' and open_count > 0:
                result.append(char)     # Valid closing - matches an open
                open_count -= 1         # Decrement unmatched count
            
            elif char != ')':
                result.append(char)     # Keep non-parenthesis characters
        
        # Early return if no unmatched open parentheses
        if open_count == 0:
            return ''.join(result)
        
        # PASS 2: Right to left scan
        # Remove excess open parentheses
        for i in range(len(result) - 1, -1, -1):
            if result[i] == '(' and open_count > 0:
                result[i] = ''          # Remove unmatched open parenthesis
                open_count -= 1         # Update unmatched count
        
        # Join remaining characters into final string
        return ''.join(result)
