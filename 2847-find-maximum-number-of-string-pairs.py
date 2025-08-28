# # 2847 - Find Maximum Number of String Pairs
#
# Difficulty: Easy
#
# You are given a 0-indexed array words consisting of distinct strings.
#
# The string words[i] can be paired with the string words[j] if:
#
#
# The string words[i] is equal to the reversed string of words[j]. 0 <= i < j <
# words.length.
#
#
# Return the maximum number of pairs that can be formed from the array words.
#
# Note that each string can belong in at most one pair.
#
#
# Example 1:
#
#
# Input: words = ["cd","ac","dc","ca","zz"] Output: 2 Explanation: In this
# example, we can form 2 pair of strings in the following way:
# - We pair the 0th string with the 2nd string, as the reversed string of word[0]
#   is "dc" and is equal to words[2].
# - We pair the 1st string with the 3rd string, as the reversed string of word[1]
#   is "ca" and is equal to words[3].
# It can be proven that 2 is the maximum number of pairs that can be formed.
#
# Example 2:
#
#
# Input: words = ["ab","ba","cc"] Output: 1 Explanation: In this example, we can
# form 1 pair of strings in the following way:
# - We pair the 0th string with the 1st string, as the reversed string of words[1]
#   is "ab" and is equal to words[0].
# It can be proven that 1 is the maximum number of pairs that can be formed.
#
#
# Example 3:
#
#
# Input: words = ["aa","ab"] Output: 0 Explanation: In this example, we are unable
# to form any pair of strings.
#
#
#
# Constraints:
#
#
# 1 <= words.length <= 50 words[i].length == 2 words consists of distinct strings.
# words[i] contains only lowercase English letters.
#

from typing import List

class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        """
        Finds the maximum number of pairs where one word is the reverse of another.
        Uses a set to efficiently track seen words and check for reverses in O(1) time.
        """

        pairs = 0  # Counter for valid pairs
        word_set = set()  # Set to store words we've seen

        for word in words:
            reversed_word = word[::-1]  # Reverse the current word
            
            # If the reversed word is already in the set, we found a valid pair
            if reversed_word in word_set:
                pairs += 1  # Increment pair count
            else:
                word_set.add(word)  # Store the word for future checks

        return pairs  # Return the total number of pairs found
