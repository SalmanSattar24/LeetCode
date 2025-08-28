# # 101 - Symmetric Tree
#
# Difficulty: Easy
#
# Given the root of a binary tree, check whether it is a mirror of itself (i.e.,
# symmetric around its center).
#
#
# Example 1:
#
#
# Input: root = [1,2,2,3,4,4,3] Output: true
#
#
# Example 2:
#
#
# Input: root = [1,2,2,null,3,null,3] Output: false
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [1, 1000]. -100 <= Node.val <=
# 100
#
#
#
# Follow up: Could you solve it both recursively and iteratively?

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # Initialize queue with root pair
        queue = deque()           # Use deque for O(1) pop/append
        queue.append(root)        # Add root twice to compare with itself
        queue.append(root)

        while queue:
            # Get pair of nodes to compare
            n1 = queue.pop()      # Get node from right
            n2 = queue.pop()      # Get node from left

            # Both nodes are None - symmetric
            if not n1 and not n2:
                continue
            
            # One node is None - not symmetric
            if not n1 or not n2:
                return False
            
            # Values don't match - not symmetric
            if n1.val != n2.val:
                return False
            
            # Add children in mirror order
            queue.append(n1.left)   # Left of left
            queue.append(n2.right)  # Right of right
            queue.append(n1.right)  # Right of left
            queue.append(n2.left)   # Left of right
        
        # All pairs matched
        return True