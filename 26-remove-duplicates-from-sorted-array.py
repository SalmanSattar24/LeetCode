# # 26 - Remove Duplicates from Sorted Array
#
# Difficulty: Easy
#
# Given an integer array nums sorted in non-decreasing order, remove the
# duplicates in-place such that each unique element appears only once. The
# relative order of the elements should be kept the same. Then return the number
# of unique elements in nums.
#
# Consider the number of unique elements of nums to be k, to get accepted, you
# need to do the following things:
#
#
# Change the array nums such that the first k elements of nums contain the unique
# elements in the order they were present in nums initially. The remaining
# elements of nums are not important as well as the size of nums. Return k.
#
#
# Custom Judge:
#
# The judge will test your solution with the following code:
#
#
# int[] nums = [...]; // Input array int[] expectedNums = [...]; // The expected
# answer with correct length
#
# int k = removeDuplicates(nums); // Calls your implementation
#
# assert k == expectedNums.length; for (int i = 0; i < k; i++) { assert nums[i] ==
# expectedNums[i]; }
#
#
# If all assertions pass, then your solution will be accepted.
#
#
# Example 1:
#
#
# Input: nums = [1,1,2] Output: 2, nums = [1,2,_] Explanation: Your function
# should return k = 2, with the first two elements of nums being 1 and 2
# respectively. It does not matter what you leave beyond the returned k (hence
# they are underscores).
#
#
# Example 2:
#
#
# Input: nums = [0,0,1,1,1,2,2,3,3,4] Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
# Explanation: Your function should return k = 5, with the first five elements of
# nums being 0, 1, 2, 3, and 4 respectively. It does not matter what you leave
# beyond the returned k (hence they are underscores).
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 3 * 104 -100 <= nums[i] <= 100 nums is sorted in non-
# decreasing order.
#

from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        Removes duplicates from a sorted array in-place such that each unique
        element appears only once. The relative order of the elements is preserved.

        The function modifies the input array 'nums' directly and returns the
        number of unique elements (k). The first k elements of 'nums' will
        contain the unique elements in their original order. The elements
        beyond the k-th position are not relevant.

        This solution uses a two-pointer approach.

        Args:
            nums (List[int]): A sorted list of integers, possibly with duplicates.

        Returns:
            int: The number of unique elements (k). The first k elements of 'nums'
                 are modified to be the unique elements.
        """

        # --- Handle Edge Cases ---
        # If the input list 'nums' is empty, there are no elements to process,
        # so the number of unique elements is 0.
        if not nums:
            return 0
        # If the input list 'nums' has only one element, it is by definition unique.
        # The number of unique elements is 1.
        elif (len(nums) == 1):
            return 1

        # --- Two-Pointer Approach ---
        # Initialize the first pointer 'i' (the "write pointer" or "slow pointer").
        # This pointer 'i' keeps track of the position where the next unique element
        # should be placed. It starts at index 0, as the first element is always
        # considered unique initially (or part of the unique sequence).
        i = 0

        # Initialize the second pointer 'j' (the "read pointer" or "fast pointer").
        # This pointer 'j' iterates through the array starting from the second element (index 1)
        # to compare elements with the one at index 'i'.
        for j in range(1, len(nums)):
            # Compare the element at the current read position 'nums[j]'
            # with the element at the last known unique position 'nums[i]'.
            if nums[i] != nums[j]:
                # If 'nums[j]' is different from 'nums[i]', it means we have found
                # a new unique element.
                # 1. Increment the write pointer 'i' to move to the next position
                #    where this new unique element will be stored.
                i += 1
                # 2. Place the new unique element 'nums[j]' at the new position 'nums[i]'.
                nums[i] = nums[j]

        # After the loop finishes, 'i' will be the index of the last unique element.
        # The number of unique elements is 'i + 1' (because indices are 0-based).
        # The first 'i + 1' elements of 'nums' now contain the unique elements
        # in sorted order.
        return i + 1

# Algorithm Explanation (Two-Pointer Technique):
# 1. Handle Edge Cases:
#    - If the array is empty, return 0.
#    - If the array has one element, return 1.
# 2. Initialize Pointers:
#    - `i` (slow pointer/write index): Starts at 0. This pointer indicates the end of the
#      processed part of the array that contains unique elements.
#    - `j` (fast pointer/read index): Starts at 1. This pointer iterates through the array
#      to find new unique elements.
# 3. Iterate and Compare:
#    - Loop with `j` from 1 to the end of the array.
#    - In each iteration, compare `nums[j]` with `nums[i]`.
#    - If `nums[j]` is DIFFERENT from `nums[i]`:
#      - It means `nums[j]` is a new unique element.
#      - Increment `i` (to point to the next position for a unique element).
#      - Copy `nums[j]` to `nums[i]`.
#    - If `nums[j]` is THE SAME as `nums[i]`:
#      - It's a duplicate. Do nothing with `i` or `nums[i]`. Simply let `j` advance
#        to check the next element.
# 4. Result:
#    - After the loop, the elements from `nums[0]` to `nums[i]` are the unique elements.
#    - The number of unique elements is `i + 1`.

# Example:
# Input: nums = [0,0,1,1,1,2,2,3,3,4]
# Initial: i = 0

# j = 1, nums[0]=0, nums[1]=0. nums[i] == nums[j]. No change to i.
# j = 2, nums[0]=0, nums[2]=1. nums[i] != nums[j].
#    i becomes 1. nums[1] = nums[2] (which is 1). nums = [0,1,1,1,1,2,2,3,3,4]
# j = 3, nums[1]=1, nums[3]=1. nums[i] == nums[j]. No change to i.
# j = 4, nums[1]=1, nums[4]=1. nums[i] == nums[j]. No change to i.
# j = 5, nums[1]=1, nums[5]=2. nums[i] != nums[j].
#    i becomes 2. nums[2] = nums[5] (which is 2). nums = [0,1,2,1,1,2,2,3,3,4]
# j = 6, nums[2]=2, nums[6]=2. nums[i] == nums[j]. No change to i.
# j = 7, nums[2]=2, nums[7]=3. nums[i] != nums[j].
#    i becomes 3. nums[3] = nums[7] (which is 3). nums = [0,1,2,3,1,2,2,3,3,4]
# j = 8, nums[3]=3, nums[8]=3. nums[i] == nums[j]. No change to i.
# j = 9, nums[3]=3, nums[9]=4. nums[i] != nums[j].
#    i becomes 4. nums[4] = nums[9] (which is 4). nums = [0,1,2,3,4,2,2,3,3,4]

# Loop ends. i = 4.
# Return i + 1 = 5.
# The first 5 elements of nums are [0,1,2,3,4].

# Edge cases:
# 1. `nums = []`: Returns 0 (Correct).
# 2. `nums = [1]`: Returns 1 (Correct).
# 3. `nums = [1,1,1]`: i remains 0. Returns 0+1=1. nums becomes [1,1,1] (first 1 element is [1]). (Correct).
# 4. `nums = [1,2,3]`: i becomes 2. Returns 2+1=3. nums remains [1,2,3]. (Correct).

# Time complexity:
# - The algorithm iterates through the array with the 'j' pointer once.
# - Total: O(N), where N is the length of `nums`.

# Space complexity:
# - The modification is done in-place.
# - Only a few variables (`i`, `j`) are used for pointers.
# - Total: O(1).
