# # 780 - Max Chunks To Make Sorted
#
# Difficulty: Medium
#
# You are given an integer array arr of length n that represents a permutation of
# the integers in the range [0, n - 1].
#
# We split arr into some number of chunks (i.e., partitions), and individually
# sort each chunk. After concatenating them, the result should equal the sorted
# array.
#
# Return the largest number of chunks we can make to sort the array.
#
#
# Example 1:
#
#
# Input: arr = [4,3,2,1,0] Output: 1 Explanation: Splitting into two or more
# chunks will not return the required result. For example, splitting into [4, 3],
# [2, 1, 0] will result in [3, 4, 0, 1, 2], which isn't sorted.
#
#
# Example 2:
#
#
# Input: arr = [1,0,2,3,4] Output: 4 Explanation: We can split into two chunks,
# such as [1, 0], [2, 3, 4]. However, splitting into [1, 0], [2], [3], [4] is the
# highest number of chunks possible.
#
#
#
# Constraints:
#
#
# n == arr.length 1 <= n <= 10 0 <= arr[i] < n All the elements of arr are unique.
#

class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        n = len(arr)
        chunks = 0
        prefix_sum = 0
        sorted_prefix_sum = 0

        # Iterate over the array
        for i in range(n):
            # Update prefix sum of `arr`
            prefix_sum += arr[i]
            # Update prefix sum of the sorted array
            sorted_prefix_sum += i

            # If the two sums are equal, the two prefixes contain the same elements; a chunk can be formed
            if prefix_sum == sorted_prefix_sum:
                chunks += 1

        return chunks