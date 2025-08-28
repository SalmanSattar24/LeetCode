# # 543 - Diameter of Binary Tree
#
# Difficulty: Easy
#
# Given the root of a binary tree, return the length of the diameter of the tree.
#
# The diameter of a binary tree is the length of the longest path between any two
# nodes in a tree. This path may or may not pass through the root.
#
# The length of a path between two nodes is represented by the number of edges
# between them.
#
#
# Example 1:
#
#
# Input: root = [1,2,3,4,5] Output: 3 Explanation: 3 is the length of the path
# [4,2,1,3] or [5,2,1,3].
#
#
# Example 2:
#
#
# Input: root = [1,2] Output: 1
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [1, 104]. -100 <= Node.val <=
# 100
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Initialize the diameter to 0
        self.diameter = 0
        
        def dfs(node):
            # Base case: if the node is None, return 0
            if not node:
                return 0
            # Recursively calculate the depth of the left subtree
            left = dfs(node.left)
            # Recursively calculate the depth of the right subtree
            right = dfs(node.right)
            # Update the diameter with the maximum value of the current diameter
            # and the sum of the depths of the left and right subtrees
            self.diameter = max(self.diameter, left + right)
            # Return the depth of the current node, which is the maximum depth of
            # its left and right subtrees plus 1 (for the current node itself)
            return 1 + max(left, right)
        
        # Start the depth-first search traversal from the root
        dfs(root)
        # Return the diameter of the binary tree
        return self.diameter
