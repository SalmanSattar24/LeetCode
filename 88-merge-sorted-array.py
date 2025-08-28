# # 88 - Merge Sorted Array
#
# Difficulty: Easy
#
# You are given two integer arrays nums1 and nums2, sorted in non-decreasing
# order, and two integers m and n, representing the number of elements in nums1
# and nums2 respectively.
#
# Merge nums1 and nums2 into a single array sorted in non-decreasing order.
#
# The final sorted array should not be returned by the function, but instead be
# stored inside the array nums1. To accommodate this, nums1 has a length of m + n,
# where the first m elements denote the elements that should be merged, and the
# last n elements are set to 0 and should be ignored. nums2 has a length of n.
#
#
# Example 1:
#
#
# Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3 Output:
# [1,2,2,3,5,6] Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
# The result of the merge is [1,2,2,3,5,6] with the underlined elements coming
# from nums1.
#
#
# Example 2:
#
#
# Input: nums1 = [1], m = 1, nums2 = [], n = 0 Output: [1] Explanation: The arrays
# we are merging are [1] and []. The result of the merge is [1].
#
#
# Example 3:
#
#
# Input: nums1 = [0], m = 0, nums2 = [1], n = 1 Output: [1] Explanation: The
# arrays we are merging are [] and [1]. The result of the merge is [1]. Note that
# because m = 0, there are no elements in nums1. The 0 is only there to ensure the
# merge result can fit in nums1.
#
#
#
# Constraints:
#
#
# nums1.length == m + n nums2.length == n 0 <= m, n <= 200 1 <= m + n <= 200 -109
# <= nums1[i], nums2[j] <= 109
#
#
#
# Follow up: Can you come up with an algorithm that runs in O(m + n) time?

# Merge two sorted arrays into one sorted array in-place
# nums1 has enough space to hold elements from both arrays

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Merge nums2 into nums1 as one sorted array.
        Args:
            nums1: First sorted array with extra space at the end for nums2
            m: Number of valid elements in nums1
            nums2: Second sorted array
            n: Number of valid elements in nums2
        Returns:
            None: Modifies nums1 in-place
        """
        # Create a copy of the first m elements of nums1
        # This is needed because nums1 will be overwritten during the merge
        nums1_copy = nums1[:m]

        # Initialize pointers:
        # pn1: Pointer for nums1_copy (elements from original nums1)
        # pn2: Pointer for nums2
        # writer: Pointer for writing into nums1
        pn1, pn2, writer = 0, 0, 0

        # Iterate until all elements from nums1_copy and nums2 are merged
        while writer < (m + n):
            # Case 1: All elements from nums2 have been merged, or
            # the current element in nums1_copy is smaller or equal to the current element in nums2
            if pn2 >= n or (pn1 < m and nums1_copy[pn1] <= nums2[pn2]):
                # Write the current element from nums1_copy into nums1
                nums1[writer] = nums1_copy[pn1]
                # Move the pointer for nums1_copy forward
                pn1 += 1
                # Move the writer pointer forward
                writer += 1
            
            # Case 2: Current element in nums2 is smaller than the current element in nums1_copy
            else:
                # Write the current element from nums2 into nums1
                nums1[writer] = nums2[pn2]
                # Move the pointer for nums2 forward
                pn2 += 1
                # Move the writer pointer forward
                writer += 1

# Algorithm explanation:
# 1. nums1 initially contains the first m elements, followed by extra space for nums2.
# 2. nums2 contains n elements.
# 3. Create a copy of the first m elements of nums1 (nums1_copy) to avoid overwriting during the merge.
# 4. Use three pointers:
#    - pn1: Tracks the current position in nums1_copy.
#    - pn2: Tracks the current position in nums2.
#    - writer: Tracks the current position in nums1 where the next smallest element should be written.
# 5. Compare elements from nums1_copy and nums2:
#    - If nums1_copy[pn1] <= nums2[pn2], write nums1_copy[pn1] to nums1 and move pn1 forward.
#    - Otherwise, write nums2[pn2] to nums1 and move pn2 forward.
# 6. Continue until all elements from nums1_copy and nums2 are merged into nums1.

# Example:
# nums1 = [1,2,3,0,0,0], m = 3
# nums2 = [2,5,6], n = 3
# Step-by-step:
# nums1_copy = [1,2,3]
# writer=0, pn1=0, pn2=0 -> nums1[0] = 1
# writer=1, pn1=1, pn2=0 -> nums1[1] = 2
# writer=2, pn1=2, pn2=0 -> nums1[2] = 2
# writer=3, pn1=2, pn2=1 -> nums1[3] = 3
# writer=4, pn1=3, pn2=1 -> nums1[4] = 5
# writer=5, pn1=3, pn2=2 -> nums1[5] = 6
# Final nums1 = [1,2,2,3,5,6]

# Edge cases:
# 1. nums1 or nums2 is empty
# 2. All elements in nums1 are smaller than nums2
# 3. All elements in nums2 are smaller than nums1