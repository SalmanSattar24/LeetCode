# # 314 - Binary Tree Vertical Order Traversal
#
# Difficulty: Medium
#
# Given the root of a binary tree, return the vertical order traversal of its
# nodes' values. (i.e., from top to bottom, column by column).
#
# If two nodes are in the same row and column, the order should be from left to
# right.
#
#
# Example 1:
#
#
# Input: root = [3,9,20,null,null,15,7] Output: [[9],[3,15],[20],[7]]
#
#
# Example 2:
#
#
# Input: root = [3,9,8,4,0,1,7] Output: [[4],[9],[3,0,1],[8],[7]]
#
#
# Example 3:
#
#
# Input: root = [1,2,3,4,10,9,11,null,5,null,null,null,null,null,null,null,6]
# Output: [[4],[2,5],[1,10,9,6],[3],[11]]
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [0, 100]. -100 <= Node.val <=
# 100
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from typing import List, Optional
from collections import deque, defaultdict

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        Get vertical order traversal of binary tree
        Time: O(nlogn) due to sorting
        Space: O(n) for queue and hashmap
        """
        # Store nodes by column position
        column_table = defaultdict(list)  # {column -> [node values]}

        # BFS queue with (node, column) pairs
        queue = deque([(root, 0)])  # Start root at column 0

        # Process nodes level by level
        while queue:
            node, col = queue.popleft()

            if node:  # Skip None nodes
                # Add node to its column bucket
                column_table[col].append(node.val)

                # Add children with updated columns
                queue.append((node.left, col - 1))   # Left goes -1
                queue.append((node.right, col + 1))  # Right goes +1
        
        # Get columns in sorted order
        sorted_columns = sorted(column_table.keys())

        # Build result list from sorted columns
        result = []
        for col in sorted_columns:
            result.append(column_table[col])
        
        return result

