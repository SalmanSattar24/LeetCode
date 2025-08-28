# # 20 - Valid Parentheses
#
# Difficulty: Easy
#
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
# determine if the input string is valid.
#
# An input string is valid if:
#
#
# Open brackets must be closed by the same type of brackets. Open brackets must be
# closed in the correct order. Every close bracket has a corresponding open
# bracket of the same type.
#
#
#
# Example 1:
#
#
# Input: s = "()"
#
# Output: true
#
#
# Example 2:
#
#
# Input: s = "()[]{}"
#
# Output: true
#
#
# Example 3:
#
#
# Input: s = "(]"
#
# Output: false
#
#
# Example 4:
#
#
# Input: s = "([])"
#
# Output: true
#
#
# Example 5:
#
#
# Input: s = "([)]"
#
# Output: false
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 104 s consists of parentheses only '()[]{}'.
#

class Solution:
    def isValid(self, s: str) -> bool:
        """
        Determines if a string containing only parentheses '()', curly braces '{}',
        and square brackets '[]' is valid.

        A string is valid if:
        1. Open brackets must be closed by the same type of brackets.
        2. Open brackets must be closed in the correct order.
        3. Every close bracket has a corresponding open bracket of the same type.

        Args:
            s (str): The input string containing parentheses.

        Returns:
            bool: True if the string is valid, False otherwise.
        """

        # Initialize an empty stack to keep track of open brackets encountered.
        stack = []

        # Define a mapping between closing brackets and their corresponding opening brackets.
        mapping = {")": "(", "}": "{", "]": "["}

        # Iterate through each character in the input string.
        for char in s:

            # If the character is a closing bracket.
            if char in mapping:
                # Try to pop the top element from the stack.
                # If the stack is empty, assign a dummy value '#' to top_element.
                top_element = stack.pop() if stack else '#'

                # Check if the popped opening bracket matches the corresponding opening bracket
                # for the current closing bracket (from the 'mapping').
                # If they don't match, the string is invalid.
                if mapping[char] != top_element:
                    return False

            # If the character is an opening bracket, push it onto the stack.
            # We expect to find a corresponding closing bracket later.
            else:
                stack.append(char)

        # After iterating through the entire string, if the stack is empty,
        # it means all open brackets have been correctly closed.
        # If the stack is not empty, it means there are unclosed open brackets,
        # and the string is invalid.
        return not stack