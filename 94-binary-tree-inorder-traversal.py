# # 94 - Binary Tree Inorder Traversal
#
# Difficulty: Easy
#
# Given the root of a binary tree, return the inorder traversal of its nodes'
# values.
#
#
# Example 1:
#
#
# Input: root = [1,null,2,3]
#
# Output: [1,3,2]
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
# Output: [4,2,6,5,7,1,3,9,8]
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
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # Result list to store inorder values
        res = []

        # Handle empty tree case
        if not root:
            return []

        def inorderRecursive(node):
            # Base case: leaf node
            if not node:
                return
            
            # Recursively process left subtree
            if node.left:
                inorder(node.left)
            
            # Process current node
            res.append(node.val)

            # Recursively process right subtree
            if node.right:
                inorder(node.right)

        # Start traversal from root
        # inorderRecursive(root)
        

        def inorderIterative(node):
            # Stack to simulate recursion
            stack = []

            # Continue while we have nodes to process
            while stack or node:
                # Push all left children onto stack
                while node:
                    stack.append(node)    # Save for later processing
                    node = node.left      # Move to left child
                
                # Process current node
                node = stack.pop()        # Get last saved node
                res.append(node.val)      # Add to result
                
                # Move to right subtree
                node = node.right         # Process right child next

            
        # Start iterative traversal
        inorderIterative(root)

        # Return collected values
        return res