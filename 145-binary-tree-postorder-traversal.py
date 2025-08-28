# # 145 - Binary Tree Postorder Traversal
#
# Difficulty: Easy
#
# Given the root of a binary tree, return the postorder traversal of its nodes'
# values.
#
#
# Example 1:
#
#
# Input: root = [1,null,2,3]
#
# Output: [3,2,1]
#
# Explanation:
#
#
#
#
# Example 2:
#
#
# Input: root = [1,2,3,4,5,null,8,null,null,6,7,9]
#
# Output: [4,6,7,5,2,9,8,3,1]
#
# Explanation:
#
#
#
#
# Example 3:
#
#
# Input: root = []
#
# Output: []
#
#
# Example 4:
#
#
# Input: root = [1]
#
# Output: [1]
#
#
#
# Constraints:
#
#
# The number of the nodes in the tree is in the range [0, 100]. -100 <= Node.val
# <= 100
#
#
#
# Follow up: Recursive solution is trivial, could you do it iteratively?

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from typing import List, Optional
from collections import deque

class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # Handle empty tree
        if not root:
            return []

        # Initialize data structures
        result = []              # Store traversal order
        stack = deque()          # Track nodes to process
        visited = set()          # Track processed nodes

        # Start with root
        stack.append(root)
        visited.add(root)

        while stack:
            # Peek at top node
            current = stack[-1]

            # Process left child if exists and not visited
            if current.left and current.left not in visited:
                stack.append(current.left)
                visited.add(current.left)

            # Process right child if exists and not visited
            elif current.right and current.right not in visited:
                stack.append(current.right)
                visited.add(current.right)

            # Both children processed (or none exist)
            else:
                # Add current node value and pop
                current = stack.pop()
                result.append(current.val)
        
        return result

