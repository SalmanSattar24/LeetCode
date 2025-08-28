# # 943 - Sum of Subarray Minimums
#
# Difficulty: Medium
#
# Given an array of integers arr, find the sum of min(b), where b ranges over
# every (contiguous) subarray of arr. Since the answer may be large, return the
# answer modulo 109 + 7.
#
#
# Example 1:
#
#
# Input: arr = [3,1,2,4] Output: 17 Explanation: Subarrays are [3], [1], [2], [4],
# [3,1], [1,2], [2,4], [3,1,2], [1,2,4], [3,1,2,4]. Minimums are 3, 1, 2, 4, 1, 1,
# 2, 1, 1, 1. Sum is 17.
#
#
# Example 2:
#
#
# Input: arr = [11,81,94,43,3] Output: 444
#
#
#
# Constraints:
#
#
# 1 <= arr.length <= 3 * 104 1 <= arr[i] <= 3 * 104
#

class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        """
        Calculates the sum of the minimum elements of all possible subarrays of the given array.

        Args:
            arr: A list of integers representing the input array.

        Returns:
            An integer representing the sum of the minimums of all subarrays, modulo 10^9 + 7.
        """
        MOD = 10 ** 9 + 7  # Define the modulus to prevent integer overflow.
        stack = []  # Initialize an empty stack to store (index, number) pairs.
        res = 0      # Initialize the result variable to store the sum of minimums.

        arr = [float('-inf')] + arr + [float('-inf')]  # Pad the array with negative infinity
        # This padding simplifies the boundary conditions when calculating left and right
        # boundaries for subarrays.  It ensures that every element, including those
        # at the original start and end of 'arr', will eventually be popped from the stack.

        for index, num in enumerate(arr):
            # Iterate through the padded array. 'index' is the index of the current element,
            # and 'num' is the value of the current element.

            while stack and stack[-1][1] > num:
                # While the stack is not empty and the number at the top of the stack is greater
                # than the current number:  This means we've found a new minimum for some subarrays.
                idx, val = stack.pop()  # Pop the (index, number) pair from the top of the stack.
                # 'idx' is the index of the previous minimum, and 'val' is its value.

                # Calculate the number of subarrays where 'val' is the minimum.
                # 'left' is the number of subarrays where 'val' is the minimum and end at 'idx'.
                # 'right' is the number of subarrays where 'val' is the minimum and start at 'idx'.
                left = idx - stack[-1][0] if stack else idx + 1
                right = index - idx

                # Add the contribution of 'val' to the total sum.
                # The number of subarrays where 'val' is the minimum is 'left * right'.
                # We multiply this by 'val' to get the sum of the minimums for those subarrays.
                # We take the modulo to prevent overflow.
                res = (res + (val * left * right) % MOD) % MOD

            stack.append((index, num))  # Push the current (index, number) pair onto the stack.
            # The stack maintains elements in increasing order.

        return res  # Return the total sum of the minimums of all subarrays.
