# # 451 - Sort Characters By Frequency
#
# Difficulty: Medium
#
# Given a string s, sort it in decreasing order based on the frequency of the
# characters. The frequency of a character is the number of times it appears in
# the string.
#
# Return the sorted string. If there are multiple answers, return any of them.
#
#
# Example 1:
#
#
# Input: s = "tree" Output: "eert" Explanation: 'e' appears twice while 'r' and
# 't' both appear once. So 'e' must appear before both 'r' and 't'. Therefore
# "eetr" is also a valid answer.
#
#
# Example 2:
#
#
# Input: s = "cccaaa" Output: "aaaccc" Explanation: Both 'c' and 'a' appear three
# times, so both "cccaaa" and "aaaccc" are valid answers. Note that "cacaca" is
# incorrect, as the same characters must be together.
#
#
# Example 3:
#
#
# Input: s = "Aabb" Output: "bbAa" Explanation: "bbaA" is also a valid answer, but
# "Aabb" is incorrect. Note that 'A' and 'a' are treated as two different
# characters.
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 5 * 105 s consists of uppercase and lowercase English letters
# and digits.
#

from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        """
        Sorts the characters in the string 's' based on their frequency in descending order.
        Uses bucket sort to efficiently group characters by frequency.
        """

        # Step 1: Create a bucket list where index i represents characters appearing i times.
        # The maximum frequency a character can have is len(s), so we create (len(s) + 1) buckets.
        bucket = [[] for _ in range(len(s) + 1)]

        # Step 2: Count the frequency of each character in the string using Counter.
        s_counter = Counter(s)  # Returns a dictionary-like object {char: frequency}

        # Step 3: Place characters into buckets based on their frequency.
        for char, freq in s_counter.items():
            bucket[freq].append(char)  # Store the character in the bucket corresponding to its frequency

        # Step 4: Build the result string by iterating through the buckets in reverse order.
        # This ensures that characters with higher frequency appear first.
        res = []

        # Iterate from the highest frequency bucket down to the lowest (reverse order).
        for i in reversed(range(len(s) + 1)):
            for char in bucket[i]:  # Retrieve characters stored in the bucket
                res.append(char * i)  # Append the character 'i' times to the result list

        # Step 5: Join the list into a final sorted string and return it.
        return ''.join(res)
