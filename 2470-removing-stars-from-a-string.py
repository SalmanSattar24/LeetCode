# # 2470 - Removing Stars From a String
#
# Difficulty: Medium
#
# You are given a string s, which contains stars *.
#
# In one operation, you can:
#
#
# Choose a star in s. Remove the closest non-star character to its left, as well
# as remove the star itself.
#
#
# Return the string after all stars have been removed.
#
# Note:
#
#
# The input will be generated such that the operation is always possible. It can
# be shown that the resulting string will always be unique.
#
#
#
# Example 1:
#
#
# Input: s = "leet**cod*e" Output: "lecoe" Explanation: Performing the removals
# from left to right:
# - The closest character to the 1st star is 't' in "leet**cod*e". s becomes
#   "lee*cod*e".
# - The closest character to the 2nd star is 'e' in "lee*cod*e". s becomes
#   "lecod*e".
# - The closest character to the 3rd star is 'd' in "lecod*e". s becomes "lecoe".
# There are no more stars, so we return "lecoe".
#
# Example 2:
#
#
# Input: s = "erase*****" Output: "" Explanation: The entire string is removed, so
# we return an empty string.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s consists of lowercase English letters and stars *. The
# operation above can be performed on s.
#

class Solution:
    def removeStars(self, s: str) -> str:
        """
        Processes a string where '*' characters act as backspaces, deleting the preceding character.

        The operation should be performed from left to right. If a '*' appears at the beginning
        of the string or after another '*', it deletes nothing.

        For example:
        - "leet**cod*e" becomes "lecoe"
        - "erase*" becomes "erase"
        - "aa*a*" becomes "a"

        Args:
            s (str): The input string containing letters and '*' characters.

        Returns:
            str: The string after processing the '*' backspaces.
        """

        # Initialize an empty stack to build the resulting string.
        stack = []

        # Iterate through each character in the input string.
        for char in s:

            # If the current character is a '*', it acts as a backspace.
            if char == '*' and stack:
                # Pop the last character added to the stack.
                stack.pop()

            # If the current character is not a '*', it's a regular letter.
            else:
                # Append the letter to the stack.
                stack.append(char)

        # After processing all characters, the stack contains the characters of the final string.
        # Join the characters in the stack to form the resulting string.
        return ''.join(stack)