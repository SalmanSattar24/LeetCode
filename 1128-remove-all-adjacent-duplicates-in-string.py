# # 1128 - Remove All Adjacent Duplicates In String
#
# Difficulty: Easy
#
# You are given a string s consisting of lowercase English letters. A duplicate
# removal consists of choosing two adjacent and equal letters and removing them.
#
# We repeatedly make duplicate removals on s until we no longer can.
#
# Return the final string after all such duplicate removals have been made. It can
# be proven that the answer is unique.
#
#
# Example 1:
#
#
# Input: s = "abbaca" Output: "ca" Explanation: For example, in "abbaca" we could
# remove "bb" since the letters are adjacent and equal, and this is the only
# possible move.  The result of this move is that the string is "aaca", of which
# only "aa" is possible, so the final string is "ca".
#
#
# Example 2:
#
#
# Input: s = "azxxzy" Output: "ay"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s consists of lowercase English letters.
#

class Solution:
    def removeDuplicates(self, s: str) -> str:
        """
        Removes adjacent duplicate characters from a string.

        For example:
        - "abbaca" becomes "ca"
        - "azxxzy" becomes "ay"

        Args:
            s (str): The input string.

        Returns:
            str: The string with adjacent duplicates removed.
        """

        # Initialize an empty stack to keep track of characters.
        stack = []

        # Get the length of the input string (although it's not strictly necessary for the logic).
        str_len = len(s)

        # Iterate through each character in the input string.
        for char in s:

            # Check if the stack is not empty AND the current character is the same as the top element of the stack.
            if stack and char == stack[-1]:
                # If they are the same (an adjacent duplicate), remove the top element from the stack.
                stack.pop()

            # If the stack is empty OR the current character is different from the top of the stack.
            else:
                # Push the current character onto the stack.
                stack.append(char)

        # After processing all characters, the stack will contain the characters of the string
        # with adjacent duplicates removed, in the correct order.
        # Join the characters in the stack to form the final string.
        return ''.join(stack)