# # 540 - Single Element in a Sorted Array
#
# Difficulty: Medium
#
# You are given a sorted array consisting of only integers where every element
# appears exactly twice, except for one element which appears exactly once.
#
# Return the single element that appears only once.
#
# Your solution must run in O(log n) time and O(1) space.
#
#
# Example 1: Input: nums = [1,1,2,3,3,4,4,8,8] Output: 2 Example 2: Input: nums =
# [3,3,7,7,10,11,11] Output: 10
#
#
# Constraints:
#
#
# 1 <= nums.length <= 105 0 <= nums[i] <= 105
#

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
            
        if nums[0] != nums[1]:
            return nums[0]
        
        elif nums[-1] != nums[-2]:
            return nums[-1]


        left, right = 0, len(nums) - 1
        #  0 1 2 3 4 5 6 7 8 
        # [1,1,2,3,3,4,4,8,8]

        while left <= right:

            mid = (left + right) // 2

            if (
                nums[mid] != nums[mid - 1] and
                nums[mid] != nums[mid + 1]
            ):
                return nums[mid]
            
            elif(
                mid % 2 == 0 and nums[mid + 1] == nums[mid] or
                mid % 2 == 1 and nums[mid - 1] == nums[mid]
            ):

                left = mid + 1
            
            elif(
                mid % 2 == 1 and nums[mid + 1] == nums[mid] or
                mid % 2 == 0 and nums[mid - 1] == nums[mid]
            ):

                right = mid - 1
        
