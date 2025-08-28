# # 4 - Median of Two Sorted Arrays
#
# Difficulty: Hard
#
# Given two sorted arrays nums1 and nums2 of size m and n respectively, return the
# median of the two sorted arrays.
#
# The overall run time complexity should be O(log (m+n)).
#
#
# Example 1:
#
#
# Input: nums1 = [1,3], nums2 = [2] Output: 2.00000 Explanation: merged array =
# [1,2,3] and median is 2.
#
#
# Example 2:
#
#
# Input: nums1 = [1,2], nums2 = [3,4] Output: 2.50000 Explanation: merged array =
# [1,2,3,4] and median is (2 + 3) / 2 = 2.5.
#
#
#
# Constraints:
#
#
# nums1.length == m nums2.length == n 0 <= m <= 1000 0 <= n <= 1000 1 <= m + n <=
# 2000 -106 <= nums1[i], nums2[i] <= 106
#

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        """
        Finds the median of two sorted arrays.

        Args:
            nums1: A sorted list of integers.
            nums2: A sorted list of integers.

        Returns:
            The median of the two sorted arrays as a float.
        """

        if len(nums2) < len(nums1):
            # Ensure nums1 is the shorter array. This simplifies the binary search logic.
            nums1, nums2 = nums2, nums1

        l1, l2 = len(nums1), len(nums2)  # Lengths of the two arrays.
        total = l1 + l2             # Total length of the merged array.
        half = total // 2           # Half the total length (used for finding the partition).

        left, right = 0, l1 - 1  # Initialize the binary search pointers for the shorter array (nums1).
        # 'left' and 'right' define the search space for the partition in nums1.

        while True:
            # Binary search loop.

            mid1 = (left + right) // 2  # Calculate the middle index for nums1. This is our potential partition.
            mid2 = half - mid1 - 2    # Calculate the corresponding middle index for nums2.
            # The goal is to partition both arrays such that the number of elements
            # on the left side of the partitions equals 'half'.  The -2 is because
            # mid1 and mid2 are indices and we want the elements to the left.

            nums1_left = nums1[mid1] if mid1 >= 0 else float('-inf')
            nums1_right = nums1[mid1 + 1] if (mid1 + 1) < l1 else float('inf')
            # Get the left and right elements around the partition in nums1.
            # Handle edge cases where mid1 is out of bounds (at the beginning or end of the array)
            # by using negative and positive infinity.

            nums2_left = nums2[mid2] if mid2 >= 0 else float('-inf')
            nums2_right = nums2[mid2 + 1] if (mid2 + 1) < l2 else float('inf')
            # Get the left and right elements around the partition in nums2.
            # Handle edge cases similarly.

            # Check if the partition is correct.  The condition is:
            # 1. All elements on the left side of the partitions should be less than or equal to
            #    all elements on the right side of the partitions.
            # 2.  nums1_left <= nums2_right  and nums2_left <= nums1_right
            if nums1_left <= nums2_right and nums2_left <= nums1_right:
                # If the partition is correct, we've found the median.

                if total % 2 == 1:
                    # If the total number of elements is odd, the median is the smallest element
                    # on the right side of the partition.
                    return min(nums1_right, nums2_right)
                else:
                    # If the total number of elements is even, the median is the average of the
                    # largest element on the left side and the smallest element on the right side.
                    return (max(nums1_left, nums2_left) + min(nums1_right, nums2_right)) / 2

            elif nums1_right < nums2_left:
                # If the partition is incorrect and nums1_right is too small, we need to move the
                # partition in nums1 to the right.
                left = mid1 + 1
            else:
                # If the partition is incorrect and nums1_left is too large, we need to move the
                # partition in nums1 to the left.
                right = mid1 - 1
