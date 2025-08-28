# # 95 - Unique Binary Search Trees II
#
# Difficulty: Medium
#
# Given an integer n, return all the structurally unique BST's (binary search
# trees), which has exactly n nodes of unique values from 1 to n. Return the
# answer in any order.
#
#
# Example 1:
#
#
# Input: n = 3 Output:
# [[1,null,2,null,3],[1,null,3,2],[2,1,3],[3,1,null,null,2],[3,2,null,1]]
#
#
# Example 2:
#
#
# Input: n = 1 Output: [[1]]
#
#
#
# Constraints:
#
#
# 1 <= n <= 8
#

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        # If n is 0, there are no trees to generate, return an empty list
        if n == 0:
            return []
        @cache
        # Helper function to generate all unique BSTs for values between start and end
        def generateSubTrees(start, end):
            # If start is greater than end, return a list with None indicating no tree
            if start > end:
                return [None]
            
            all_trees = []  # List to store all unique BSTs

            # Iterate through all values from start to end to consider each value as root
            for root in range(start, end + 1):
                # Recursively generate all possible left subtrees with values less than root
                left_trees = generateSubTrees(start, root - 1)
                # Recursively generate all possible right subtrees with values greater than root
                right_trees = generateSubTrees(root + 1, end)

                # Combine each left and right subtree with the current root
                for left in left_trees:
                    for right in right_trees:
                        # Create a new tree with the current root, left subtree, and right subtree
                        current_tree = TreeNode(root, left, right)
                        # Add the current tree to the list of all trees
                        all_trees.append(current_tree)
                
            # Return all unique BSTs for the current range
            return all_trees
        
        # Generate all unique BSTs for values from 1 to n
        return generateSubTrees(1, n)