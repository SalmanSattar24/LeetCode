# # 111 - Minimum Depth of Binary Tree
#
# Difficulty: Easy
#
# Given a binary tree, find its minimum depth.
#
# The minimum depth is the number of nodes along the shortest path from the root
# node down to the nearest leaf node.
#
# Note: A leaf is a node with no children.
#
#
# Example 1:
#
#
# Input: root = [3,9,20,null,null,15,7] Output: 2
#
#
# Example 2:
#
#
# Input: root = [2,null,3,null,4,null,5,null,6] Output: 5
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [0, 105]. -1000 <= Node.val <=
# 1000
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
from typing import Optional

class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        """
        Find minimum depth of binary tree using BFS.
        Args:
            root: Root node of binary tree
        Returns:
            int: Minimum depth from root to nearest leaf
        """
        # Handle empty tree case
        if not root:
            return 0
        
        # Initialize queue for BFS
        # Use deque for O(1) append/pop operations
        queue = deque()
        
        # Add root node with initial depth 1
        # Store tuples of (node, depth) to track levels
        queue.append((root, 1))

        # Process nodes level by level
        while queue:
            # Get next node and its depth from queue
            node, depth = queue.popleft()

            # Found a leaf node (no children)
            # This is guaranteed to be at minimum depth due to BFS
            if not node.left and not node.right:
                return depth
            
            # Add left child with incremented depth
            if node.left:
                queue.append((node.left, depth + 1))
            
            # Add right child with incremented depth
            if node.right:
                queue.append((node.right, depth + 1))

# Test cases:
# Input: [] -> Output: 0
# Input: [3,9,20,null,null,15,7] -> Output: 2
# Input: [2,null,3,null,4,null,5] -> Output: 5