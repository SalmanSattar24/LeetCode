# # 3396 - Valid Word
#
# Difficulty: Easy
#
# A word is considered valid if:
#
#
# It contains a minimum of 3 characters. It contains only digits (0-9), and
# English letters (uppercase and lowercase). It includes at least one vowel. It
# includes at least one consonant.
#
#
# You are given a string word.
#
# Return true if word is valid, otherwise, return false.
#
# Notes:
#
#
# 'a', 'e', 'i', 'o', 'u', and their uppercases are vowels. A consonant is an
# English letter that is not a vowel.
#
#
#
# Example 1:
#
#
# Input: word = "234Adas"
#
# Output: true
#
# Explanation:
#
# This word satisfies the conditions.
#
#
# Example 2:
#
#
# Input: word = "b3"
#
# Output: false
#
# Explanation:
#
# The length of this word is fewer than 3, and does not have a vowel.
#
#
# Example 3:
#
#
# Input: word = "a3$e"
#
# Output: false
#
# Explanation:
#
# This word contains a '$' character and does not have a consonant.
#
#
#
# Constraints:
#
#
# 1 <= word.length <= 20 word consists of English uppercase and lowercase letters,
# digits, '@', '#', and '$'.
#

class Solution:
    def isValid(self, word: str) -> bool:
        """
        This function checks if a given word is valid based on the following criteria:
        1. The word must contain at least 3 characters.
        2. The word must contain at least one vowel.
        3. The word must contain at least one consonant.
        4. The word must only contain alphanumeric characters (letters and digits).
        """
        
        # Initialize variables to track the length of the word,
        # and whether it contains at least one vowel and one consonant
        length = 0
        contains_vowel = False
        contains_consonant = False

        # Iterate through each character in the word
        for c in word:
            # Check if the character is a digit (0-9)
            if 48 <= ord(c) <= 57:
                length += 1  # Increment the length counter
            # Check if the character is a letter (A-Z or a-z)
            elif ( 
                65 <= ord(c) <= 90 or  # Uppercase letters
                97 <= ord(c) <= 122    # Lowercase letters
            ):
                # Check if the character is a vowel
                if c.lower() in 'aeiou':
                    contains_vowel = True  # Mark that the word contains a vowel
                else:
                    contains_consonant = True  # Mark that the word contains a consonant
                
                length += 1  # Increment the length counter
            else:
                # If the character is neither a digit nor a letter, return False
                return False
        
        # After iterating through the word, check if it meets the criteria
        if length >= 3 and contains_vowel and contains_consonant:
            return True
        
        # Debug prints (can be removed in production code)
        # print(contains_consonant)
        # print(contains_vowel)
        # print(length)
        
        # If the word does not meet the criteria, return False
        return False