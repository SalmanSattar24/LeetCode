# # 110 - Balanced Binary Tree
#
# Difficulty: Easy
#
# Given a binary tree, determine if it is height-balanced.
#
#
# Example 1:
#
#
# Input: root = [3,9,20,null,null,15,7] Output: true
#
#
# Example 2:
#
#
# Input: root = [1,2,2,3,3,null,null,4,4] Output: false
#
#
# Example 3:
#
#
# Input: root = [] Output: true
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [0, 5000]. -104 <= Node.val <=
# 104
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node):
            """
            Depth-first search to check balance and calculate height.
            Args:
                node: Current tree node
            Returns:
                tuple: (is_balanced, height)
                - is_balanced: True if subtree is balanced
                - height: Height of current subtree
            """
            # Base case: empty node is balanced with height 0
            if not node:
                return (True, 0)
            
            # Recursively check left and right subtrees
            # left[0] = balance status, left[1] = height
            left = dfs(node.left)
            right = dfs(node.right)

            # Check if current node is balanced:
            # 1. Both subtrees must be balanced (left[0] and right[0])
            # 2. Height difference must be <= 1
            balanced = (
                left[0] and right[0] and  # Subtrees balanced
                abs(left[1] - right[1]) <= 1  # Heights differ by at most 1
            )

            # Return current status and height
            # Height = 1 + max height of subtrees
            return [balanced, 1 + max(left[1], right[1])]
        
        # Return only balance status from root
        return dfs(root)[0]