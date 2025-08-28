# # 496 - Next Greater Element I
#
# Difficulty: Easy
#
# The next greater element of some element x in an array is the first greater
# element that is to the right of x in the same array.
#
# You are given two distinct 0-indexed integer arrays nums1 and nums2, where nums1
# is a subset of nums2.
#
# For each 0 <= i < nums1.length, find the index j such that nums1[i] == nums2[j]
# and determine the next greater element of nums2[j] in nums2. If there is no next
# greater element, then the answer for this query is -1.
#
# Return an array ans of length nums1.length such that ans[i] is the next greater
# element as described above.
#
#
# Example 1:
#
#
# Input: nums1 = [4,1,2], nums2 = [1,3,4,2] Output: [-1,3,-1] Explanation: The
# next greater element for each value of nums1 is as follows:
# - 4 is underlined in nums2 = [1,3,4,2]. There is no next greater element, so the
#   answer is -1.
# - 1 is underlined in nums2 = [1,3,4,2]. The next greater element is 3.
# - 2 is underlined in nums2 = [1,3,4,2]. There is no next greater element, so the
#   answer is -1.
#
#
# Example 2:
#
#
# Input: nums1 = [2,4], nums2 = [1,2,3,4] Output: [3,-1] Explanation: The next
# greater element for each value of nums1 is as follows:
# - 2 is underlined in nums2 = [1,2,3,4]. The next greater element is 3.
# - 4 is underlined in nums2 = [1,2,3,4]. There is no next greater element, so the
#   answer is -1.
#
#
#
# Constraints:
#
#
# 1 <= nums1.length <= nums2.length <= 1000 0 <= nums1[i], nums2[i] <= 104 All
# integers in nums1 and nums2 are unique. All the integers of nums1 also appear in
# nums2.
#
#
#
# Follow up: Could you find an O(nums1.length + nums2.length) solution?

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """
        Finds the next greater element for each element in nums1 within nums2.

        Args:
            nums1: A list of integers.
            nums2: A list of integers.

        Returns:
            A list of integers where each element is the next greater element in nums2
            for the corresponding element in nums1. If no greater element exists, -1 is used.
        """
        stack = []      # Initialize an empty stack to store elements from nums2.
        hashmap = {}    # Initialize an empty hashmap (dictionary) to store the mapping between
                        # an element from nums2 and its next greater element in nums2.
        res = [-1] * len(nums1)  # Initialize the result array with -1.  This array will store the
                                 # next greater elements for elements in nums1.  We initialize it
                                 # with -1 because that's the default value if no greater element is found.

        for n in nums2:
            # Iterate through each number 'n' in nums2.

            if not stack or stack[-1] > n:
                # If the stack is empty or the top element of the stack is greater than the current
                # number 'n', it means there's no greater element for the top of the stack yet.
                stack.append(n)  # Push 'n' onto the stack. The stack maintains a decreasing order.
            else:
                # If the current number 'n' is greater than the top element of the stack, it means
                # we've found the next greater element for some elements in the stack.
                while stack and stack[-1] < n:
                    # While the stack is not empty and the top element of the stack is less than 'n':
                    val = stack.pop()         # Pop the top element from the stack.
                    hashmap[val] = n  # Store the mapping: the next greater element for 'val' is 'n'.
                stack.append(n)  # After processing the smaller elements, push 'n' onto the stack.

        # At this point, the hashmap contains the next greater element for each element in nums2
        # that has a greater element within nums2.  Elements remaining in the stack do not have
        # a greater element in nums2.

        for i, n in enumerate(nums1):
            # Iterate through each number 'n' in nums1, along with its index 'i'.
            if n in hashmap:
                # If 'n' is found in the hashmap, it means we found its next greater element in nums2.
                res[i] = hashmap[n]  # Retrieve the next greater element from the hashmap and store it
                                     # in the result array at the corresponding index 'i'.

        return res  # Return the result array.
