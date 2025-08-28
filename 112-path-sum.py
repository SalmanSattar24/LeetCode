# # 112 - Path Sum
#
# Difficulty: Easy
#
# Given the root of a binary tree and an integer targetSum, return true if the
# tree has a root-to-leaf path such that adding up all the values along the path
# equals targetSum.
#
# A leaf is a node with no children.
#
#
# Example 1:
#
#
# Input: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22 Output:
# true Explanation: The root-to-leaf path with the target sum is shown.
#
#
# Example 2:
#
#
# Input: root = [1,2,3], targetSum = 5 Output: false Explanation: There are two
# root-to-leaf paths in the tree: (1 --> 2): The sum is 3. (1 --> 3): The sum is
# 4. There is no root-to-leaf path with sum = 5.
#
#
# Example 3:
#
#
# Input: root = [], targetSum = 0 Output: false Explanation: Since the tree is
# empty, there are no root-to-leaf paths.
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [0, 5000]. -1000 <= Node.val <=
# 1000 -1000 <= targetSum <= 1000
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        """
        Check if tree has root-to-leaf path summing to targetSum
        Args:
            root: Root node of binary tree
            targetSum: Target path sum to find
        Returns:
            bool: True if path sum exists, False otherwise
        """
        
        # Handle empty tree case - no valid path sum possible
        if not root:
            return False

        def dfs(node: TreeNode, acc: int) -> bool:
            """
            Depth-first search helper to track path sums
            Args:
                node: Current tree node
                acc: Accumulated sum up to current node
            Returns:
                bool: True if path with target sum found
            """
            # Add current node's value to running sum
            acc += node.val
            
            # Check if leaf node (no children)
            # Return if accumulated sum equals target
            if not node.right and not node.left:
                return acc == targetSum
            
            # Explore left subtree if exists
            # Return True if valid path found
            if node.left:
                if dfs(node.left, acc):
                    return True
            
            # Explore right subtree if exists
            # Return True if valid path found
            if node.right:
                if dfs(node.right, acc):
                    return True
            
            # No valid path found in either subtree
            return False
        
        # Start DFS from root with initial sum of 0
        return dfs(root, 0)

        