# # 249 - Group Shifted Strings
#
# Difficulty: Medium
#
# Perform the following shift operations on a string:
#
#
# Right shift: Replace every letter with the successive letter of the English
# alphabet, where 'z' is replaced by 'a'. For example, "abc" can be right-shifted
# to "bcd" or "xyz" can be right-shifted to "yza". Left shift: Replace every
# letter with the preceding letter of the English alphabet, where 'a' is replaced
# by 'z'. For example, "bcd" can be left-shifted to "abc" or "yza" can be left-
# shifted to "xyz".
#
#
# We can keep shifting the string in both directions to form an endless shifting
# sequence.
#
#
# For example, shift "abc" to form the sequence: ... <-> "abc" <-> "bcd" <-> ...
# <-> "xyz" <-> "yza" <-> .... <-> "zab" <-> "abc" <-> ...
#
#
# You are given an array of strings strings, group together all strings[i] that
# belong to the same shifting sequence. You may return the answer in any order.
#
#
# Example 1:
#
#
# Input: strings = ["abc","bcd","acef","xyz","az","ba","a","z"]
#
# Output: [["acef"],["a","z"],["abc","bcd","xyz"],["az","ba"]]
#
#
# Example 2:
#
#
# Input: strings = ["a"]
#
# Output: [["a"]]
#
#
#
# Constraints:
#
#
# 1 <= strings.length <= 200 1 <= strings[i].length <= 50 strings[i] consists of
# lowercase English letters.
#

from collections import defaultdict
from typing import List

class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        """
        Groups strings that belong to the same shifting sequence.
        A shifting sequence is defined by cyclic shifts where 'abc' -> 'bcd' -> 'xyz' -> 'yza' -> 'zab' -> 'abc'.
        Strings in the same sequence have the same relative shifts between characters.
        """

        # Helper function to normalize a letter based on its shift value
        def shiftLetter(letter, shift):
            """
            Shifts a letter backwards by 'shift' positions in the alphabet.
            Ensures cyclic behavior using modulo 26.
            """
            shifted_letter = chr(((ord(letter) - shift) % 26) + ord('a'))
            return shifted_letter

        # Helper function to generate a hash for a word based on its shifting pattern
        def generateHash(word):
            """
            Converts a word into a normalized form where all characters are shifted relative to the first character.
            This ensures that words in the same shifting sequence produce the same hash.
            """
            shift = ord(word[0])  # Use the first character as the reference shift
            string_builder = []  # Stores the transformed characters

            for char in word:
                letter = shiftLetter(char, shift)  # Normalize each letter
                string_builder.append(letter)  # Append to the result list

            return ''.join(string_builder)  # Convert list to string

        # Dictionary to store groups of words with the same shifting pattern
        strings_dict = defaultdict(list)

        # Iterate through each string and classify it based on its shifting pattern
        for string in strings:
            string_hash = generateHash(string)  # Compute the hash for the string
            strings_dict[string_hash].append(string)  # Group strings with the same hash

        # Convert dictionary values into a list of grouped strings
        res = [group for group in strings_dict.values()]
        return res
