# # 2695 - Find Score of an Array After Marking All Elements
#
# Difficulty: Medium
#
# You are given an array nums consisting of positive integers.
#
# Starting with score = 0, apply the following algorithm:
#
#
# Choose the smallest integer of the array that is not marked. If there is a tie,
# choose the one with the smallest index. Add the value of the chosen integer to
# score. Mark the chosen element and its two adjacent elements if they exist.
# Repeat until all the array elements are marked.
#
#
# Return the score you get after applying the above algorithm.
#
#
# Example 1:
#
#
# Input: nums = [2,1,3,4,5,2] Output: 7 Explanation: We mark the elements as
# follows:
# - 1 is the smallest unmarked element, so we mark it and its two adjacent
#   elements: [2,1,3,4,5,2].
# - 2 is the smallest unmarked element, so we mark it and its left adjacent
#   element: [2,1,3,4,5,2].
# - 4 is the only remaining unmarked element, so we mark it: [2,1,3,4,5,2].
# Our score is 1 + 2 + 4 = 7.
#
#
# Example 2:
#
#
# Input: nums = [2,3,5,1,3,2] Output: 5 Explanation: We mark the elements as
# follows:
# - 1 is the smallest unmarked element, so we mark it and its two adjacent
#   elements: [2,3,5,1,3,2].
# - 2 is the smallest unmarked element, since there are two of them, we choose the
#   left-most one, so we mark the one at index 0 and its right adjacent element:
#   [2,3,5,1,3,2].
# - 2 is the only remaining unmarked element, so we mark it: [2,3,5,1,3,2].
# Our score is 1 + 2 + 2 = 5.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 1 <= nums[i] <= 106
#

class Solution:
    def findScore(self, nums: List[int]) -> int:
        # Import heap functions and List type
        from heapq import heappush, heappop
        from typing import List

        # Initialize a min-heap to store (number, index) tuples
        heap = []
        for index, num in enumerate(nums):
            heappush(heap, (num, index))  # Push each number with its index into the heap

        # Create a list to keep track of marked indices
        marked = [False] * len(nums)

        # Initialize the result variable to accumulate the total score
        res = 0

        # Continue processing until the heap is empty
        while heap:
            # Pop the smallest number along with its index from the heap
            num, idx = heappop(heap)
            
            # Check if the current index has not been marked
            if not marked[idx]:
                # Add the number to the result as it's part of the score
                res += num
                # Mark the current index to indicate it's been used
                marked[idx] = True

                # Mark the previous index if it exists
                if idx - 1 >= 0:
                    marked[idx - 1] = True
                
                # Mark the next index if it exists
                if idx + 1 < len(nums):
                    marked[idx + 1] = True
        
        # Return the calculated total score
        return res