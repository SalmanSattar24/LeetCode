# # 280 - Wiggle Sort
#
# Difficulty: Medium
#
# Given an integer array nums, reorder it such that nums[0] <= nums[1] >= nums[2]
# <= nums[3]....
#
# You may assume the input array always has a valid answer.
#
#
# Example 1:
#
#
# Input: nums = [3,5,2,1,6,4] Output: [3,5,1,6,2,4] Explanation: [1,6,2,5,3,4] is
# also accepted.
#
#
# Example 2:
#
#
# Input: nums = [6,6,5,6,3,8] Output: [6,6,5,6,3,8]
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 5 * 104 0 <= nums[i] <= 104 It is guaranteed that there will
# be an answer for the given input nums.
#
#
#
# Follow up: Could you solve the problem in O(n) time complexity?

from typing import List

class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Reorders the given list `nums` in-place such that:
        nums[0] <= nums[1] >= nums[2] <= nums[3] ...
        
        This ensures a "wiggle" pattern where elements alternate between peaks and valleys.
        """

        def swap(left: int, right: int):
            """
            Swaps the elements at indices `left` and `right` in the `nums` list.
            This is used to correct positions where the wiggle condition is violated.
            """
            nums[left], nums[right] = nums[right], nums[left]

        # Iterate through the list, checking adjacent elements
        for i in range(len(nums) - 1):
            """
            The condition checks:
            - If `i` is even, `nums[i]` should be <= `nums[i+1]`
            - If `i` is odd, `nums[i]` should be >= `nums[i+1]`
            
            If either condition is violated, swap the elements to restore the wiggle pattern.
            """
            if (
                i % 2 == 0 and (nums[i] > nums[i + 1]) or
                i % 2 == 1 and (nums[i] < nums[i + 1])
            ):
                swap(i, i + 1)
        
        # The function modifies `nums` in-place, so no return is needed.
       
            
            
            
            
            
            
            
            
            
            