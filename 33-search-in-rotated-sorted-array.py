# # 33 - Search in Rotated Sorted Array
#
# Difficulty: Medium
#
# There is an integer array nums sorted in ascending order (with distinct values).
#
# Prior to being passed to your function, nums is possibly left rotated at an
# unknown index k (1 <= k < nums.length) such that the resulting array is
# [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]
# (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and
# become [4,5,6,7,0,1,2].
#
# Given the array nums after the possible rotation and an integer target, return
# the index of target if it is in nums, or -1 if it is not in nums.
#
# You must write an algorithm with O(log n) runtime complexity.
#
#
# Example 1: Input: nums = [4,5,6,7,0,1,2], target = 0 Output: 4 Example 2: Input:
# nums = [4,5,6,7,0,1,2], target = 3 Output: -1 Example 3: Input: nums = [1],
# target = 0 Output: -1
#
#
# Constraints:
#
#
# 1 <= nums.length <= 5000 -104 <= nums[i] <= 104 All values of nums are unique.
# nums is an ascending array that is possibly rotated. -104 <= target <= 104
#

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time Complexity: O(log N)
        # This is a classic binary search algorithm. In each step, the search
        # space (the portion of the array being considered) is halved.
        # This leads to a logarithmic time complexity, making it very efficient
        # for large input arrays.

        # Space Complexity: O(1)
        # The algorithm uses a constant amount of extra space. It only
        # requires a few variables (left, right, mid, mid_num) to store
        # indices and values, regardless of the size of the input array.
        # No auxiliary data structures that scale with 'N' are used.

        # Initialize the 'left' and 'right' pointers.
        # 'left' points to the beginning of the array (index 0).
        # 'right' points to the end of the array (last index).
        left, right = 0, len(nums) - 1

        # The core binary search loop.
        # The loop continues as long as 'left' is less than or equal to 'right'.
        # This condition ensures that the search space is valid and includes
        # the scenario where only one element remains (left == right),
        # guaranteeing that this single element is also checked.
        while left <= right:
            # Calculate the middle index.
            # Using integer division `//` ensures `mid` is always a whole number.
            # This calculation method helps prevent potential integer overflow
            # that could occur with `(left + right)` in some languages/contexts,
            # though it's less of a concern in Python.
            mid = (left + right) // 2
            # Get the value at the middle index for quick access.
            mid_num = nums[mid]

            # Check if the middle element is the target.
            # If we find the target at `mid`, we immediately return its index.
            if target == mid_num:
                return mid

            # Determine which half of the array is currently sorted.
            # Because all values are unique (as per the problem statement for Rotated Sorted Array I),
            # we can reliably determine the sorted half by comparing `nums[left]` and `mid_num`.
            # If `nums[left] <= mid_num`, it means the segment from `left` to `mid` is sorted.
            # Example: [4,5,6,7,0,1,2] -> if left=0, mid=3, mid_num=7, then nums[0] (4) <= mid_num (7) is true.
            if nums[left] <= mid_num:
                # The left half ([nums[left]...mid_num]) is sorted.
                # Now, check if the `target` falls within the range of this sorted left half.
                # `nums[left] <= target` ensures `target` is not smaller than the minimum in this sorted part.
                # `target < mid_num` ensures `target` is not larger than the maximum in this sorted part
                # (and also implicitly handles `target == mid_num`, which is already checked above).
                if nums[left] <= target < mid_num:
                    # If the target is within the sorted left half,
                    # we discard the right half and narrow our search to the left half.
                    right = mid - 1
                else:
                    # If the target is NOT in the sorted left half,
                    # it must be in the (potentially unsorted or rotated) right half.
                    # Discard the left half and narrow our search to the right half.
                    left = mid + 1
            # If `nums[left] > mid_num`, it means the left half is not sorted normally,
            # implying that the pivot (rotation point) is within or to the left of `mid`.
            # Therefore, the right half ([mid_num...nums[right]]) must be sorted.
            # Example: [6,7,0,1,2,3,4] -> if left=0, mid=3, mid_num=1, then nums[0] (6) > mid_num (1) is true.
            else:
                # The right half ([mid_num...nums[right]]) is sorted.
                # Check if the `target` falls within the range of this sorted right half.
                # `mid_num < target` ensures `target` is not smaller than the minimum in this sorted part.
                # `target <= nums[right]` ensures `target` is not larger than the maximum in this sorted part.
                if mid_num < target <= nums[right]:
                    # If the target is within the sorted right half,
                    # discard the left half and narrow our search to the right half.
                    left = mid + 1
                else:
                    # If the target is NOT in the sorted right half,
                    # it must be in the (potentially unsorted or rotated) left half.
                    # Discard the right half and narrow our search to the left half.
                    right = mid - 1

        # If the loop finishes without finding the target,
        # it means the target is not present in the array.
        # As the problem asks for the index or -1 if not found, we return -1.
        return -1