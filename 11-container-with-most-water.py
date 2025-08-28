# # 11 - Container With Most Water
#
# Difficulty: Medium
#
# You are given an integer array height of length n. There are n vertical lines
# drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
#
# Find two lines that together with the x-axis form a container, such that the
# container contains the most water.
#
# Return the maximum amount of water a container can store.
#
# Notice that you may not slant the container.
#
#
# Example 1:
#
#
# Input: height = [1,8,6,2,5,4,8,3,7] Output: 49 Explanation: The above vertical
# lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area
# of water (blue section) the container can contain is 49.
#
#
# Example 2:
#
#
# Input: height = [1,1] Output: 1
#
#
#
# Constraints:
#
#
# n == height.length 2 <= n <= 105 0 <= height[i] <= 104
#

from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        """
        Calculates the maximum amount of water a container can hold, where the container's
        boundaries are formed by vertical lines of given heights and the x-axis.

        The width of the container is the distance between the lines, and the height is
        determined by the shorter of the two lines.

        Args:
            height (List[int]): A list of non-negative integers representing the heights
                                 of the vertical lines.

        Returns:
            int: The maximum area of water the container can hold.
        """

        # Initialize two pointers, 'left' at the beginning of the height list (index 0)
        # and 'right' at the end of the height list (last index). These pointers define
        # the boundaries of the container we are currently considering.
        left, right = 0, len(height) - 1

        # Initialize a variable 'max_water' to keep track of the maximum area of water
        # found so far. Start with 0 as no area has been calculated yet.
        max_water = 0

        # Continue the process as long as the 'left' pointer is to the left of the 'right' pointer.
        # When they meet or cross, it means we have considered all possible pairs of lines.
        while left < right:

            # Calculate the area of the container formed by the lines at the 'left' and 'right' pointers.
            # The width of the container is the distance between the pointers (right - left).
            # The height of the container is determined by the shorter of the two lines:
            # min(height[left], height[right]).
            area = min(height[left], height[right]) * (right - left)

            # Update 'max_water' if the current 'area' is greater than the maximum area found so far.
            max_water = max(max_water, area)

            # The key idea here is to move the pointer that points to the shorter line inwards.
            # Why? Because moving the taller line inwards will not increase the height of the
            # container (it's limited by the shorter line), but it will decrease the width,
            # potentially leading to a smaller area. However, moving the shorter line might
            # encounter a taller line, which could then form a larger container.

            # If the height of the left line is less than the height of the right line,
            # move the left pointer one step to the right. We are looking for a potentially
            # taller line on the left that could increase the container's height.
            if height[left] < height[right]:
                left += 1
            # Otherwise (if the right line is shorter or equal in height to the left line),
            # move the right pointer one step to the left. We are looking for a potentially
            # taller line on the right.
            else:
                right -= 1

        # After the 'while' loop finishes (when 'left' is no longer less than 'right'),
        # 'max_water' will hold the maximum area of water that could be contained.
        return max_water