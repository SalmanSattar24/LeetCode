# # 31 - Next Permutation
#
# Difficulty: Medium
#
# A permutation of an array of integers is an arrangement of its members into a
# sequence or linear order.
#
#
# For example, for arr = [1,2,3], the following are all the permutations of arr:
# [1,2,3], [1,3,2], [2, 1, 3], [2, 3, 1], [3,1,2], [3,2,1].
#
#
# The next permutation of an array of integers is the next lexicographically
# greater permutation of its integer. More formally, if all the permutations of
# the array are sorted in one container according to their lexicographical order,
# then the next permutation of that array is the permutation that follows it in
# the sorted container. If such arrangement is not possible, the array must be
# rearranged as the lowest possible order (i.e., sorted in ascending order).
#
#
# For example, the next permutation of arr = [1,2,3] is [1,3,2]. Similarly, the
# next permutation of arr = [2,3,1] is [3,1,2]. While the next permutation of arr
# = [3,2,1] is [1,2,3] because [3,2,1] does not have a lexicographical larger
# rearrangement.
#
#
# Given an array of integers nums, find the next permutation of nums.
#
# The replacement must be in place and use only constant extra memory.
#
#
# Example 1:
#
#
# Input: nums = [1,2,3] Output: [1,3,2]
#
#
# Example 2:
#
#
# Input: nums = [3,2,1] Output: [1,2,3]
#
#
# Example 3:
#
#
# Input: nums = [1,1,5] Output: [1,5,1]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 100 0 <= nums[i] <= 100
#

# Implementation of next lexicographically greater permutation algorithm
# Based on the following steps:
# 1. Find first decreasing element from right
# 2. Find smallest element larger than the decreasing element
# 3. Swap these elements
# 4. Reverse the subarray after the swap position

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Modify array in-place to next lexicographically greater permutation
        Example: [1,2,3] -> [1,3,2]
                [3,2,1] -> [1,2,3]
        Time: O(n)
        Space: O(1)
        """
        def swap(idx1: int, idx2: int) -> None:
            """
            Helper function to swap elements at given indices
            Args:
                idx1: First index
                idx2: Second index
            Example: [1,2,3], idx1=0, idx2=2 -> [3,2,1]
            """
            temp = nums[idx1]
            nums[idx1] = nums[idx2]
            nums[idx2] = temp

        def reverseSection(start: int) -> None:
            """
            Helper function to reverse subarray starting from given index
            Args:
                start: Starting index for reversal
            Example: [1,3,2], start=1 -> [1,2,3]
            Uses two-pointer technique to swap elements
            """
            i, j = start, len(nums) - 1
            while i < j:
                swap(i, j)
                i += 1
                j -= 1

        # Step 1: Find first decreasing element from right
        # This element will be smaller than its next element
        # Example: in [1,5,8,4,7,6,5,3,1], first decreasing element is 4
        front = len(nums) - 2
        while front >= 0 and nums[front] >= nums[front + 1]:
            front -= 1

        # If decreasing element found (not entirely descending array)
        if front >= 0:
            # Step 2: Find smallest element larger than nums[front]
            # Search from right to get the smallest such element
            # Example: in [1,5,8,4,7,6,5,3,1], first element > 4 from right is 5
            back = len(nums) - 1
            while nums[back] <= nums[front]:
                back -= 1
            
            # Step 3: Swap these elements
            # Example: [1,5,8,4,7,6,5,3,1] -> [1,5,8,5,7,6,4,3,1]
            swap(front, back)
        
        # Step 4: Reverse all elements after front+1
        # This gives us the smallest possible next permutation
        # Example: [1,5,8,5,7,6,4,3,1] -> [1,5,8,5,1,3,4,6,7]
        reverseSection(front + 1)

# Notes:
# 1. Algorithm finds next permutation in lexicographical order
# 2. If no larger permutation exists, returns smallest permutation
# 3. Handles edge cases:
#    - Descending array (returns ascending)
#    - Single element array
#    - Empty array
# 4. Time complexity: O(n)
#    - Two passes through array maximum
# 5. Space complexity: O(1)
#    - In-place modification, no extra space