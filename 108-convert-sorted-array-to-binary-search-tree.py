# # 108 - Convert Sorted Array to Binary Search Tree
#
# Difficulty: Easy
#
# Given an integer array nums where the elements are sorted in ascending order,
# convert it to a height-balanced binary search tree.
#
#
# Example 1:
#
#
# Input: nums = [-10,-3,0,5,9] Output: [0,-3,9,-10,null,5] Explanation:
# [0,-10,5,null,-3,null,9] is also accepted:
#
#
#
# Example 2:
#
#
# Input: nums = [1,3] Output: [3,1] Explanation: [1,null,3] and [3,1] are both
# height-balanced BSTs.
#
#
#
# Constraints:
#
#
# 1 <= nums.length <= 104 -104 <= nums[i] <= 104 nums is sorted in a strictly
# increasing order.
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        """
        Convert sorted array to height-balanced BST.
        Args:
            nums: Sorted array of integers
        Returns:
            Root node of balanced BST
        """
        
        def buildBST(left: int, right: int) -> Optional[TreeNode]:
            """
            Recursive helper to build BST from array segment.
            Args:
                left: Left boundary index
                right: Right boundary index
            Returns:
                Root node of current subtree
            """
            # Base case: invalid boundaries
            if left > right:
                return None
            
            # Find middle element for balanced split
            mid = (left + right) // 2

            # Create root node with middle element
            node = TreeNode(nums[mid])

            # Recursively build left subtree
            # Use elements from left to mid-1
            node.left = buildBST(left, mid - 1)
            
            # Recursively build right subtree
            # Use elements from mid+1 to right
            node.right = buildBST(mid + 1, right)

            # Return completed subtree
            return node
        
        # Start recursive build with full array bounds
        return buildBST(0, len(nums) - 1)