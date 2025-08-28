# # 758 - Convert Binary Search Tree to Sorted Doubly Linked List
#
# Difficulty: Medium
#
# Convert a Binary Search Tree to a sorted Circular Doubly-Linked List in place.
#
# You can think of the left and right pointers as synonymous to the predecessor
# and successor pointers in a doubly-linked list. For a circular doubly linked
# list, the predecessor of the first element is the last element, and the
# successor of the last element is the first element.
#
# We want to do the transformation in place. After the transformation, the left
# pointer of the tree node should point to its predecessor, and the right pointer
# should point to its successor. You should return the pointer to the smallest
# element of the linked list.
#
#
# Example 1:
#
#
#
#
# Input: root = [4,2,5,1,3]
#
#
# Output: [1,2,3,4,5]
#
# Explanation: The figure below shows the transformed BST. The solid line
# indicates the successor relationship, while the dashed line means the
# predecessor relationship.
#
#
#
# Example 2:
#
#
# Input: root = [2,1,3] Output: [1,2,3]
#
#
#
# Constraints:
#
#
# The number of nodes in the tree is in the range [0, 2000]. -1000 <= Node.val <=
# 1000 All the values of the tree are unique.
#

"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

# Convert Binary Search Tree to Circular Doubly Linked List in-place
# Uses inorder traversal to maintain sorted order

class Solution:
    def treeToDoublyList(self, root: 'Optional[Node]') -> 'Optional[Node]':
        """
        Convert BST to circular doubly-linked list in-place
        Time: O(n) - visit each node once
        Space: O(h) - recursion stack height
        """
        def inorderDFS(node: 'Node') -> None:
            """
            Perform inorder traversal to build doubly-linked list
            Updates first and last pointers as nodes are visited
            Args:
                node: Current node being processed
            """
            nonlocal first, last  # Track head and tail of list

            if node:
                # 1. Process left subtree
                inorderDFS(node.left)
                
                # 2. Process current node
                if last:
                    # Connect current node with previous node
                    node.left = last    # Current points back to previous
                    last.right = node   # Previous points forward to current
                else:
                    # First node found in inorder traversal
                    # This will be head of final list
                    first = node
                
                # Update last to current node
                last = node
                
                # 3. Process right subtree
                inorderDFS(node.right)
            else:
                return None

        # Handle empty tree
        if not root:
            return None
        
        # Initialize head and tail pointers
        first, last = None, None
        
        # Build doubly-linked list via inorder traversal
        inorderDFS(root)

        # Make list circular by connecting head and tail
        first.left = last   # Head points back to tail
        last.right = first  # Tail points forward to head

        return first

# Algorithm explanation:
# 1. Uses inorder traversal to process nodes in sorted order
# 2. As each node is visited:
#    - Connect it to previous node (if exists)
#    - Update first/last pointers
# 3. Finally connects first and last to make circular
#
# Example: Tree:     4
#                  /   \
#                 2     5
#                / \
#               1   3
#
# Traversal steps:
# Visit 1: first=1, last=1
# Visit 2: first=1, last=2, connect 1<->2
# Visit 3: first=1, last=3, connect 2<->3
# Visit 4: first=1, last=4, connect 3<->4
# Visit 5: first=1, last=5, connect 4<->5
# Final: connect 5->1 and 1->5

# Test cases:
# [] -> None
# [4,2,5,1,3] -> 1<->2<->3<->4<->5<->1
# [1] -> 1<->1