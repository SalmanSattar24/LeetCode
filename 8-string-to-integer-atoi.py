# # 8 - String to Integer (atoi)
#
# Difficulty: Medium
#
# Implement the myAtoi(string s) function, which converts a string to a 32-bit
# signed integer.
#
# The algorithm for myAtoi(string s) is as follows:
#
#
# Whitespace: Ignore any leading whitespace (" "). Signedness: Determine the sign
# by checking if the next character is '-' or '+', assuming positivity if neither
# present. Conversion: Read the integer by skipping leading zeros until a non-
# digit character is encountered or the end of the string is reached. If no digits
# were read, then the result is 0. Rounding: If the integer is out of the 32-bit
# signed integer range [-231, 231 - 1], then round the integer to remain in the
# range. Specifically, integers less than -231 should be rounded to -231, and
# integers greater than 231 - 1 should be rounded to 231 - 1.
#
#
# Return the integer as the final result.
#
#
# Example 1:
#
#
# Input: s = "42"
#
# Output: 42
#
# Explanation:
#
#
# The underlined characters are what is read in and the caret is the current
# reader position. Step 1: "42" (no characters read because there is no leading
# whitespace) ^ Step 2: "42" (no characters read because there is neither a '-'
# nor '+') ^ Step 3: "42" ("42" is read in) ^
#
#
#
# Example 2:
#
#
# Input: s = " -042"
#
# Output: -42
#
# Explanation:
#
#
# Step 1: "   -042" (leading whitespace is read and ignored) ^ Step 2: "   -042"
# ('-' is read, so the result should be negative) ^ Step 3: "   -042" ("042" is
# read in, leading zeros ignored in the result) ^
#
#
#
# Example 3:
#
#
# Input: s = "1337c0d3"
#
# Output: 1337
#
# Explanation:
#
#
# Step 1: "1337c0d3" (no characters read because there is no leading whitespace) ^
# Step 2: "1337c0d3" (no characters read because there is neither a '-' nor '+') ^
# Step 3: "1337c0d3" ("1337" is read in; reading stops because the next character
# is a non-digit) ^
#
#
#
# Example 4:
#
#
# Input: s = "0-1"
#
# Output: 0
#
# Explanation:
#
#
# Step 1: "0-1" (no characters read because there is no leading whitespace) ^ Step
# 2: "0-1" (no characters read because there is neither a '-' nor '+') ^ Step 3:
# "0-1" ("0" is read in; reading stops because the next character is a non-digit)
# ^
#
#
#
# Example 5:
#
#
# Input: s = "words and 987"
#
# Output: 0
#
# Explanation:
#
# Reading stops at the first non-digit character 'w'.
#
#
#
# Constraints:
#
#
# 0 <= s.length <= 200 s consists of English letters (lower-case and upper-case),
# digits (0-9), ' ', '+', '-', and '.'.
#

class Solution:
    def myAtoi(self, s: str) -> int:
        """
        Converts string to 32-bit signed integer following atoi rules.
        
        Args:
            s: Input string containing number (e.g., "   -42")
            
        Returns:
            int: Converted 32-bit integer value
            
        Rules:
            1. Skip leading whitespace
            2. Handle optional +/- sign
            3. Convert digits until non-digit found
            4. Handle 32-bit integer overflow
        """
        # Initialize variables
        result = 0          # Stores the converted number
        sign = 1           # 1 for positive, -1 for negative
        MAX_INT = 2**31 - 1  # Maximum 32-bit integer (2147483647)
        MIN_INT = -2**31     # Minimum 32-bit integer (-2147483648)
        ptr = 0            # Pointer to current character in string

        # Skip all leading whitespace
        # Example: "   123" -> ptr moves to first non-space
        while ptr < len(s) and s[ptr].isspace():
            ptr += 1
        
        # Handle optional sign character
        # Example: "-123" -> sets sign = -1
        if ptr < len(s) and (s[ptr] == '+' or s[ptr] == '-'):
            if s[ptr] == '-':
                sign = -1
            ptr += 1
        
        # Process digits and build integer
        while ptr < len(s) and s[ptr].isdigit():
            # Convert current character to digit
            digit = int(s[ptr])

            # Check for integer overflow
            # Case 1: result > MAX_INT//10 (definitely overflows)
            # Case 2: result = MAX_INT//10 and digit > MAX_INT%10 (overflows with this digit)
            if (
                result > MAX_INT // 10 or
                (result == MAX_INT // 10 and digit > MAX_INT % 10)
            ):
                return MAX_INT if sign == 1 else MIN_INT
            
            # Build number: multiply current result by 10 and add digit
            # Example: "123" -> 1, 12, 123
            result = result * 10 + digit

            ptr += 1
        
        # Apply sign and return final result
        return sign * result