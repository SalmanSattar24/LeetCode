# # 22 - Generate Parentheses
#
# Difficulty: Medium
#
# Given n pairs of parentheses, write a function to generate all combinations of
# well-formed parentheses.
#
#
# Example 1: Input: n = 3 Output: ["((()))","(()())","(())()","()(())","()()()"]
# Example 2: Input: n = 1 Output: ["()"]
#
#
# Constraints:
#
#
# 1 <= n <= 8
#

from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        Generates all valid combinations of parentheses.

        Args:
            n: The number of pairs of parentheses.

        Returns:
            A list of strings, where each string is a valid parentheses combination.

        Notes:
            -   This function uses a backtracking approach to explore all possible combinations.
            -   'opening' and 'closing' track the remaining open and close parentheses to add.
            -   The 'answer' list stores the current combination being built.
            -   A valid combination is achieved when opening == closing == 0.
            -   The conditions (opening > 0) and (closing > opening) ensure that we only add
                valid parentheses sequences (e.g., we don't close before opening).
        """
        res = []  # Initialize a list to store the valid parentheses combinations.

        answer = []  # Initialize a list to store the current parentheses combination
        # being built during the backtracking process.  This acts as a stack.

        def backtracking(opening: int, closing: int) -> None:
            """
            Recursively generates parentheses combinations using backtracking.

            Args:
                opening: The number of remaining open parentheses to add.
                closing: The number of remaining closing parentheses to add.

            Notes:
                -   This is a recursive function that explores all possible paths.
                -   The base case is when both 'opening' and 'closing' are 0,
                    indicating a complete and valid combination.
                -   The function adds an open parenthesis if 'opening' > 0 and adds
                    a close parenthesis if 'closing' > 'opening' to maintain validity.
                -   After exploring a path, the last added parenthesis is removed
                    ('popped') to backtrack and explore other possibilities.
            """
            if opening == closing == 0:  # Base case:  A valid combination is complete.
                res.append(''.join(answer))  # Add the current combination to the result list.
                return  # Backtrack.

            # Recursive case: Explore adding an open parenthesis.
            if opening > 0:
                answer.append('(')  # Add an open parenthesis to the current combination.
                backtracking(opening - 1, closing)  # Recursively call backtracking with one less open parenthesis.
                answer.pop()  # Backtrack: Remove the open parenthesis to explore other combinations.

            # Recursive case: Explore adding a closing parenthesis.
            if closing > opening:
                answer.append(')')  # Add a closing parenthesis to the current combination.
                backtracking(opening, closing - 1)  # Recursively call backtracking with one less closing parenthesis.
                answer.pop()  # Backtrack: Remove the closing parenthesis to explore other combinations.

        # Start the backtracking process with the initial number of open and close parentheses.
        backtracking(n, n)

        return res  # Return the list of valid parentheses combinations.
