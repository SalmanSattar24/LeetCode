# # 2212 - Removing Minimum and Maximum From Array
#
# Difficulty: Medium
#
# You are given a 0-indexed array of distinct integers nums.
#
# There is an element in nums that has the lowest value and an element that has
# the highest value. We call them the minimum and maximum respectively. Your goal
# is to remove both these elements from the array.
#
# A deletion is defined as either removing an element from the front of the array
# or removing an element from the back of the array.
#
# Return the minimum number of deletions it would take to remove both the minimum
# and maximum element from the array.
#
#
# Example 1:
#
#
# Input: nums = [2,10,7,5,4,1,8,6] Output: 5 Explanation: The minimum element in
# the array is nums[5], which is 1. The maximum element in the array is nums[1],
# which is 10. We can remove both the minimum and maximum by removing 2 elements
# from the front and 3 elements from the back. This results in 2 + 3 = 5
# deletions, which is the minimum number possible.
#
#
# Example 2:
#
#
# Input: nums = [0,-4,19,1,8,-2,-3,5] Output: 3 Explanation: The minimum element
# in the array is nums[1], which is -4. The maximum element in the array is
# nums[2], which is 19. We can remove both the minimum and maximum by removing 3
# elements from the front. This results in only 3 deletions, which is the minimum
# number possible.
#
#
# Example 3:
#
#
# Input: nums = [101] Output: 1 Explanation: There is only one element in the
# array, which makes it both the minimum and maximum element. We can remove it
# with 1 deletion.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 -105 <= nums[i] <= 105 The integers in nums are
# distinct.
#

class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        """
        Calculates the minimum number of deletions required to remove
        both the minimum and maximum elements from the array.

        There are three scenarios to consider:
        1. Remove both from the front.
        2. Remove both from the back.
        3. Remove one from the front and the other from the back.

        Time Complexity: O(N) - We iterate through the array once to find
                         the min/max elements and their indices. All other
                         calculations are constant time.
        Space Complexity: O(1) - We only use a few variables to store
                          indices and values, regardless of array size.
        """

        n = len(nums)

        # Handle edge cases for very small arrays directly.
        # If 0, 1, or 2 elements, we just remove all of them.
        if n <= 2:
            return n

        # Initialize variables to find the minimum and maximum elements
        # and their respective indices.
        min_val = float('inf')
        max_val = float('-inf')
        min_idx, max_idx = -1, -1 # Using -1 to indicate not found yet

        # First pass: Find the minimum and maximum elements and their indices.
        for i, num in enumerate(nums):
            if num < min_val:
                min_val = num
                min_idx = i
            if num > max_val:
                max_val = num
                max_idx = i

        # Determine which index is closer to the front (smaller index)
        # and which is closer to the back (larger index).
        # This helps in calculating deletions more consistently.
        first_to_remove_idx = min(min_idx, max_idx)
        second_to_remove_idx = max(min_idx, max_idx)

        # Calculate deletions for the three scenarios:

        # Scenario 1: Remove both elements by deleting only from the front.
        # This requires deleting all elements up to and including the second element found.
        deletions_from_front = second_to_remove_idx + 1

        # Scenario 2: Remove both elements by deleting only from the back.
        # This requires deleting all elements from the first element found (from the end)
        # to the end of the array.
        deletions_from_back = n - first_to_remove_idx

        # Scenario 3: Remove one element from the front and the other from the back.
        # This involves deleting elements from the front up to the first element found,
        # AND deleting elements from the back starting from the second element found.
        deletions_front_and_back = (first_to_remove_idx + 1) + (n - second_to_remove_idx)

        # The minimum number of deletions is the smallest of these three scenarios.
        return min(
            deletions_from_front,
            deletions_from_back,
            deletions_front_and_back
        )