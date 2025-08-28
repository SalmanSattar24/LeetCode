# # 144 - Binary Tree Preorder Traversal
#
# Difficulty: Easy
#
# Given the root of a binary tree, return the preorder traversal of its nodes'
# values.
#
#
# Example 1:
#
#
# Input: root = [1,null,2,3]
#
# Output: [1,2,3]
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
# Output: [1,2,4,5,6,7,3,8,9]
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
# The number of nodes in the tree is in the range [0, 100]. -100 <= Node.val <=
# 100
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
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # Handle empty tree case
        if not root:
            return []

        # Initialize result list and stack
        result = []          # Store traversal order
        stack = deque()      # Use deque as stack (LIFO)
        stack.append(root)   # Start with root node

        # Process nodes while stack not empty
        while stack:
            # Pop and process current node
            current = stack.pop()         # Get next node
            result.append(current.val)    # Add to result (VISIT)

            # Push right first (will be processed last)
            if current.right:
                stack.append(current.right)
            # Push left second (will be processed first)
            if current.left:
                stack.append(current.left)

        return result

# Test cases:
# [1,null,2,3] -> [1,2,3]
# [] -> []
# [1] -> [1]
# [1,2,3,4,5] -> [1,2,4,5,3]