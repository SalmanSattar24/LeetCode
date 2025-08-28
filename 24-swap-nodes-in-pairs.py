# # 24 - Swap Nodes in Pairs
#
# Difficulty: Medium
#
# Given a linked list, swap every two adjacent nodes and return its head. You must
# solve the problem without modifying the values in the list's nodes (i.e., only
# nodes themselves may be changed.)
#
#
# Example 1:
#
#
# Input: head = [1,2,3,4]
#
# Output: [2,1,4,3]
#
# Explanation:
#
#
#
#
# Example 2:
#
#
# Input: head = []
#
# Output: []
#
#
# Example 3:
#
#
# Input: head = [1]
#
# Output: [1]
#
#
# Example 4:
#
#
# Input: head = [1,2,3]
#
# Output: [2,1,3]
#
#
#
# Constraints:
#
#
# The number of nodes in the list is in the range [0, 100]. 0 <= Node.val <= 100
#

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # If the list is empty or has only one node, no swap is needed.
        if not head or not head.next:
            return head
        
        # Set the new head of the swapped list to be the second node.
        # After the first swap, the original second node becomes the new head.
        new_head = head.next

        # Start with the first node as 'current'. This pointer will be used to traverse the list.
        current = head

        # Process pairs of nodes until we run out of nodes to swap.
        while current and current.next:
            # 'first' is the current node (first in the pair to be swapped).
            first = current
            # 'second' is the node immediately after current (second in the pair).
            second = current.next
            # 'third' is the node following the pair; it might be None if we are at the end.
            third = second.next

            # Swap operation: make the second node point to the first.
            # This reverses the order of 'first' and 'second'.
            second.next = first
            # Link the first node to the third node (which could be None).
            first.next = third 

            # Check if there is a valid pair starting at 'third' 
            # (i.e., third exists and it has a next node).
            if third and third.next:
                # Here we update the connection from the swapped pair to the next pair.
                # Instead of linking 'first' directly to 'third', we bypass 'third'
                # to link with the node after 'third' (which becomes the new head of the next swap).
                first.next = third.next
                # Move the 'current' pointer to start at 'third', preparing to swap the next pair.
                current = third
            else:
                # If there is no next pair (either third is None or third.next is None), 
                # then we break out.
                break
        
        # Return the new head of the modified list.
        return new_head