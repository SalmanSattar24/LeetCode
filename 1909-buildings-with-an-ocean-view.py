# # 1909 - Buildings With an Ocean View
#
# Difficulty: Medium
#
# There are n buildings in a line. You are given an integer array heights of size
# n that represents the heights of the buildings in the line.
#
# The ocean is to the right of the buildings. A building has an ocean view if the
# building can see the ocean without obstructions. Formally, a building has an
# ocean view if all the buildings to its right have a smaller height.
#
# Return a list of indices (0-indexed) of buildings that have an ocean view,
# sorted in increasing order.
#
#
# Example 1:
#
#
# Input: heights = [4,2,3,1] Output: [0,2,3] Explanation: Building 1 (0-indexed)
# does not have an ocean view because building 2 is taller.
#
#
# Example 2:
#
#
# Input: heights = [4,3,2,1] Output: [0,1,2,3] Explanation: All the buildings have
# an ocean view.
#
#
# Example 3:
#
#
# Input: heights = [1,3,2,4] Output: [3] Explanation: Only building 3 has an ocean
# view.
#
#
#
# Constraints:
#
#
# 1 <= heights.length <= 105 1 <= heights[i] <= 109
#

class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        """
        Finds the indices of buildings that have an unobstructed view of the ocean (to the right).

        Args:
            heights: A list of integers representing the heights of the buildings.

        Returns:
            A list of integers representing the indices of the buildings with an ocean view,
            sorted in ascending order.
        """
        stack = []  # Initialize an empty stack to store the heights of buildings that can see the ocean.
        ans = []    # Initialize an empty list to store the indices of buildings with an ocean view.

        for i in range(len(heights) - 1, -1, -1):
            # Iterate through the buildings from right to left.
            # i represents the index of the current building.
            h = heights[i]  # Get the height of the current building.

            if not stack or stack[-1] < h:
                # If the stack is empty (meaning no buildings to the right) or the current building
                # is taller than the last building in the stack (meaning it has an unobstructed view
                # of the ocean compared to the buildings to its right):
                ans.append(i)  # Add the index of the current building to the result list.
                stack.append(h)  # Add the height of the current building to the stack.  The stack
                                 # maintains a decreasing order of building heights from right to left
                                 # of buildings that can see the ocean.
            else:
                # If the current building is not taller than the last building in the stack, it
                # doesn't have an unobstructed view of the ocean, so we skip it.
                continue  # No action needed, move to the next building.

        return ans[::-1]  # Reverse the result list to get the indices in ascending order, as
                         # required by the problem description.  Since we iterated from right to
                         # left, the indices in 'ans' are in descending order.

    




''' Monotonic Stack Space Optimization '''

# class Solution:
#     def findBuildings(self, heights: List[int]) -> List[int]:
#         n = len(heights)
#         answer = []
#         max_height = -1
        
#         for current in reversed(range(n)):
#             # If there is no building higher (or equal) than the current one to its right,
#             # push it in the answer array.
#             if max_height < heights[current]:
#                 answer.append(current)
            
#                 # Update max building till now.
#                 max_height = heights[current]
        
#         answer.reverse()
#         return answer