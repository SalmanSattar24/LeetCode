# # 1770 - Minimum Deletions to Make Character Frequencies Unique
#
# Difficulty: Medium
#
# A string s is called good if there are no two different characters in s that
# have the same frequency.
#
# Given a string s, return the minimum number of characters you need to delete to
# make s good.
#
# The frequency of a character in a string is the number of times it appears in
# the string. For example, in the string "aab", the frequency of 'a' is 2, while
# the frequency of 'b' is 1.
#
#
# Example 1:
#
#
# Input: s = "aab" Output: 0 Explanation: s is already good.
#
#
# Example 2:
#
#
# Input: s = "aaabbbcc" Output: 2 Explanation: You can delete two 'b's resulting
# in the good string "aaabcc". Another way it to delete one 'b' and one 'c'
# resulting in the good string "aaabbc".
#
# Example 3:
#
#
# Input: s = "ceabaacb" Output: 2 Explanation: You can delete both 'c's resulting
# in the good string "eabaab". Note that we only care about characters that are
# still in the string at the end (i.e. frequency of 0 is ignored).
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 s contains only lowercase English letters.
#

from collections import Counter

class Solution:
    def minDeletions(self, s: str) -> int:
        """
        Calculates the minimum number of deletions required to make
        all character frequencies unique in the string s.

        A string is 'good' if no two different characters have the same frequency.
        Frequencies of 0 are ignored.

        Approach: Greedy Algorithm
        1. Count the frequencies of all characters in the string.
        2. Iterate through the frequencies, starting from the most frequent.
        3. For each frequency, if it's already present in a 'used_frequencies' set,
           decrement the current frequency until it becomes unique or reaches 0.
           Each decrement counts as one deletion.
        4. Add the unique (and non-zero) frequency to the 'used_frequencies' set.

        Time Complexity: O(N + K log K) or O(N + MaxFreq * K) in worst case (simplified to O(N) dominant parts).
                         N is the length of the string `s`.
                         K is the number of unique characters (at most 26 for English lowercase).
                         MaxFreq is the maximum frequency of any character (at most N).
                         - Counter takes O(N).
                         - Sorting frequencies takes O(K log K) where K is at most 26.
                         - The loop iterating through sorted frequencies: In the worst case,
                           a frequency might be decremented many times. However, the total
                           number of decrements across all frequencies cannot exceed the
                           sum of all initial frequencies (N) because each deletion
                           reduces a character's count.
                         So, the dominant part is O(N) for building the counter and then
                         processing the frequencies in total. A more precise upper bound
                         for the frequency adjustment part is O(Sum of Frequencies), which is O(N).
                         Alternatively, if we consider MaxFreq as a separate variable, it's O(K + MaxFreq).

        Space Complexity: O(K) for the `Counter` and `used_frequencies` set.
                          K is the number of unique characters (at most 26).
        """

        # Step 1: Count character frequencies.
        # Example: s = "aaabbbcc" -> counter = {'a': 3, 'b': 3, 'c': 2}
        char_counts = Counter(s)

        # Step 2: Extract frequencies and sort them in descending order.
        # Processing higher frequencies first simplifies the greedy choice.
        # Example: frequencies = [3, 3, 2]
        frequencies = sorted(char_counts.values())

        # Step 3: Use a set to keep track of frequencies that are already 'taken'.
        # This allows for O(1) average time complexity for checking uniqueness.
        used_frequencies = set()

        # Initialize the total number of deletions.
        total_deletions = 0

        # Step 4: Iterate through the sorted frequencies.
        for freq in frequencies:
            current_freq = freq
            # While the current frequency is not unique (already in our set)
            # and is greater than 0 (we can still delete characters).
            while current_freq in used_frequencies and current_freq > 0:
                current_freq -= 1  # Decrement the frequency (i.e., delete a character)
                total_deletions += 1 # Increment deletion count

            # If the frequency becomes unique and is greater than 0, add it to our set.
            # A frequency of 0 means the character has been entirely deleted,
            # so it doesn't need to be tracked in the set.
            if current_freq > 0:
                used_frequencies.add(current_freq)

        return total_deletions