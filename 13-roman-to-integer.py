# # 13 - Roman to Integer
#
# Difficulty: Easy
#
# Roman numerals are represented by seven different symbols: I, V, X, L, C, D and
# M.
#
#
# Symbol       Value I             1 V             5 X             10 L
# 50 C             100 D             500 M             1000
#
# For example, 2 is written as II in Roman numeral, just two ones added together.
# 12 is written as XII, which is simply X + II. The number 27 is written as XXVII,
# which is XX + V + II.
#
# Roman numerals are usually written largest to smallest from left to right.
# However, the numeral for four is not IIII. Instead, the number four is written
# as IV. Because the one is before the five we subtract it making four. The same
# principle applies to the number nine, which is written as IX. There are six
# instances where subtraction is used:
#
#
# I can be placed before V (5) and X (10) to make 4 and 9. X can be placed before
# L (50) and C (100) to make 40 and 90. C can be placed before D (500) and M
# (1000) to make 400 and 900.
#
#
# Given a roman numeral, convert it to an integer.
#
#
# Example 1:
#
#
# Input: s = "III" Output: 3 Explanation: III = 3.
#
#
# Example 2:
#
#
# Input: s = "LVIII" Output: 58 Explanation: L = 50, V= 5, III = 3.
#
#
# Example 3:
#
#
# Input: s = "MCMXCIV" Output: 1994 Explanation: M = 1000, CM = 900, XC = 90 and
# IV = 4.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 15 s contains only the characters ('I', 'V', 'X', 'L', 'C',
# 'D', 'M'). It is guaranteed that s is a valid roman numeral in the range [1,
# 3999].
#

class Solution:
    def romanToInt(self, s: str) -> int:
        """
        Converts a Roman numeral string to an integer.

        Args:
            s: The Roman numeral string (e.g., "IV", "XCIX", "MCMXCIV").

        Returns:
            An integer representing the decimal value of the Roman numeral string.

        Notes:
            -   This function iterates through the Roman numeral string from left to right.
            -   It uses a dictionary to map Roman numeral characters to their integer values.
            -   The key logic handles subtractive cases (e.g., "IV", "IX", "XL", "XC", "CD", "CM").
            -   In subtractive cases, the value of the smaller numeral is subtracted
                from the value of the larger numeral that follows it.
        """
        # Dictionary to store the integer values of Roman numerals.
        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        res = 0  # Initialize the result (the integer representation) to 0.

        # Iterate through the Roman numeral string, character by character.
        for index, numeral in enumerate(s):
            # Check if the current numeral's value is greater than the previous numeral's value.
            # This condition identifies subtractive cases (e.g., IV, IX, XL, etc.).
            if index > 0 and roman[numeral] > roman[s[index - 1]]:
                # In a subtractive case, subtract twice the value of the previous numeral
                # from the current numeral's value and add the result to the total.
                # For example, in "IV", we add (5 - 2*1 = 3) to the result.
                res += roman[numeral] - 2 * roman[s[index - 1]]
            else:
                # If it's not a subtractive case (or if it's the first numeral),
                # simply add the numeral's value to the result.
                res += roman[numeral]

        return res  # Return the final integer value.
