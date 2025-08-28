# # 34 - Find First and Last Position of Element in Sorted Array
#
# Difficulty: Medium
#
# Given an array of integers nums sorted in non-decreasing order, find the
# starting and ending position of a given target value.
#
# If target is not found in the array, return [-1, -1].
#
# You must write an algorithm with O(log n) runtime complexity.
#
#
# Example 1: Input: nums = [5,7,7,8,8,10], target = 8 Output: [3,4] Example 2:
# Input: nums = [5,7,7,8,8,10], target = 6 Output: [-1,-1] Example 3: Input: nums
# = [], target = 0 Output: [-1,-1]
#
#
# Constraints:
#
#
# 0 <= nums.length <= 105 -109 <= nums[i] <= 109 nums is a non-decreasing array.
# -109 <= target <= 109
#

# Find first and last position of target in sorted array
# Uses modified binary search to find left and right bounds

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        """
        Find starting and ending indices of target in sorted array
        Returns [-1,-1] if target not found
        Time: O(log n) - two binary searches
        Space: O(1)
        """
        def binarySearch(search_left: bool) -> int:
            """
            Modified binary search that can find leftmost or rightmost target
            Args:
                search_left: If True, find leftmost target. If False, find rightmost
            Returns:
                Index of target, or -1 if not found
            """
            left, right = 0, len(nums) - 1
            index = -1  # Will store found position

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] > target:
                    # Target is in left half
                    right = mid - 1
                
                elif nums[mid] < target:
                    # Target is in right half
                    left = mid + 1
                
                else:  # nums[mid] == target
                    # Found target, but keep searching for bounds
                    index = mid

                    if search_left:
                        # Search left half for earlier occurrence
                        right = mid - 1
                    else:
                        # Search right half for later occurrence
                        left = mid + 1
                
            return index
        
        # Find leftmost and rightmost positions
        start = binarySearch(True)   # Find first occurrence
        end = binarySearch(False)    # Find last occurrence

        return [start, end]

# Algorithm explanation:
# 1. Uses two modified binary searches:
#    - First search finds leftmost target
#    - Second search finds rightmost target
#
# 2. Key modification to standard binary search:
#    - When target found, don't stop
#    - Keep searching left/right for bounds
#    - Track last found position
#
# 3. Example: nums=[5,7,7,8,8,10], target=8
#    First search (left bound):
#    - Finds 8 at index 3
#    - Continues searching left half
#    - Returns 3
#
#    Second search (right bound):
#    - Finds 8 at index 3
#    - Continues searching right half
#    - Returns 4

# Test cases:
# [5,7,7,8,8,10], 8 -> [3,4]
# [5,7,7,8,8,10], 6 -> [-1,-1]
# [], 0 -> [-1,-1]