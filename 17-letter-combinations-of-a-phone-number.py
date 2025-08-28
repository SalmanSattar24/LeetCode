# # 17 - Letter Combinations of a Phone Number
#
# Difficulty: Medium
#
# Given a string containing digits from 2-9 inclusive, return all possible letter
# combinations that the number could represent. Return the answer in any order.
#
# A mapping of digits to letters (just like on the telephone buttons) is given
# below. Note that 1 does not map to any letters.
#
#
# Example 1:
#
#
# Input: digits = "23" Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
#
#
# Example 2:
#
#
# Input: digits = "" Output: []
#
#
# Example 3:
#
#
# Input: digits = "2" Output: ["a","b","c"]
#
#
#
# Constraints:
#
#
# 0 <= digits.length <= 4 digits[i] is a digit in the range ['2', '9'].
#

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Handle empty input case
        if len(digits) == 0:
            return []

        # Phone keypad mapping of digits to letters
        letters = {
            "2": "abc",
            "3": "def", 
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        
        digits = str(digits)  # Convert input to string if needed
        L = len(digits)  # Length of input digits
        path = []  # Current combination being built
        combinations = []  # Store all valid combinations

        def backtrack(path, index):
            """
            Backtracking function to generate all combinations
            path: current combination being built
            index: current digit we're processing
            """
            # Base case: if path length equals input length, we have a valid combination
            if len(path) == len(digits):
                combinations.append(''.join(path))
                return
            
            # Get all possible letters for current digit
            possible_letter = letters[digits[index]]
            
            # Try each possible letter
            for letter in possible_letter:
                # Add current letter to path
                path.append(letter)
                
                # Recursively try next digit
                backtrack(path, index + 1)
                
                # Backtrack by removing last letter
                path.pop()
        
        # Start backtracking from empty path and first digit
        backtrack([], 0)
        return combinations

"""
Example usage:
Input: "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
"""