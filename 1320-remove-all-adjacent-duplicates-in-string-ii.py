# # 1320 - Remove All Adjacent Duplicates in String II
#
# Difficulty: Medium
#
# You are given a string s and an integer k, a k duplicate removal consists of
# choosing k adjacent and equal letters from s and removing them, causing the left
# and the right side of the deleted substring to concatenate together.
#
# We repeatedly make k duplicate removals on s until we no longer can.
#
# Return the final string after all such duplicate removals have been made. It is
# guaranteed that the answer is unique.
#
#
# Example 1:
#
#
# Input: s = "abcd", k = 2 Output: "abcd" Explanation: There's nothing to delete.
#
# Example 2:
#
#
# Input: s = "deeedbbcccbdaa", k = 3 Output: "aa" Explanation: First delete "eee"
# and "ccc", get "ddbbbdaa" Then delete "bbb", get "dddaa" Finally delete "ddd",
# get "aa"
#
# Example 3:
#
#
# Input: s = "pbbcggttciiippooaais", k = 2 Output: "ps"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 105 2 <= k <= 104 s only contains lowercase English letters.
#

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        """
        Removes consecutive duplicate characters from a string if they appear k or more times.

        The removal process continues until no more consecutive duplicate characters of length k
        or more exist.

        Args:
            s (str): The input string.
            k (int): The number of consecutive duplicates to remove.

        Returns:
            str: The string after removing all consecutive duplicates of length k or more.
        """

        # Initialize a stack to store characters of the string.
        string_stack = []

        # Initialize a stack to store the counts of consecutive occurrences of the characters
        # in the string_stack. The counts correspond to the characters at the same index
        # in string_stack.
        char_counts = []

        # Iterate through each character in the input string.
        for char in s:

            # If the stack is empty OR the current character is different from the last character
            # in the stack, it means a new sequence of characters has started.
            if not string_stack or string_stack[-1] != char:
                # Push the new character onto the string stack.
                string_stack.append(char)
                # Start the count for this new character sequence with 1.
                char_counts.append(1)

            # If the current character is the same as the last character in the stack,
            # it's a continuation of the current sequence of duplicates.
            else:
                # Increment the count of the current character sequence by popping the last count,
                # adding 1, and pushing the new count back.
                top_count = char_counts.pop() + 1
                char_counts.append(top_count)

                # Push the current character onto the string stack.
                string_stack.append(char)

                # Check if the count of the current consecutive duplicate characters has reached k.
                if char_counts[-1] == k:
                    # If the count is k, remove these k duplicate characters from the string stack.
                    for i in range(k):
                        string_stack.pop()

                    # Also, remove the corresponding count from the char_counts stack.
                    char_counts.pop()

        # After iterating through the entire input string, the string_stack will contain the
        # characters of the result. Join them to form the final string.
        return ''.join(string_stack)