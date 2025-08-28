# # 86 - Partition List
#
# Difficulty: Medium
#
# Given the head of a linked list and a value x, partition it such that all nodes
# less than x come before nodes greater than or equal to x.
#
# You should preserve the original relative order of the nodes in each of the two
# partitions.
#
#
# Example 1:
#
#
# Input: head = [1,4,3,2,5,2], x = 3 Output: [1,2,2,4,3,5]
#
#
# Example 2:
#
#
# Input: head = [2,1], x = 2 Output: [1,2]
#
#
#
# Constraints:
#
#
# The number of nodes in the list is in the range [0, 200]. -100 <= Node.val <=
# 100 -200 <= x <= 200
#

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        # Create two dummy nodes to start the smaller and bigger lists
        smaller_head = ListNode(0)
        bigger_head = ListNode(0)
        
        # Pointers to the current end of the smaller and bigger lists
        smaller = smaller_head
        bigger = bigger_head

        # Current node pointer
        cur = head

        # Traverse the original list
        while cur:
            if cur.val < x:
                # Add the node to the end of the smaller list
                smaller.next = cur
                smaller = smaller.next
            else:
                # Add the node to the end of the bigger list
                bigger.next = cur
                bigger = bigger.next
            
            # Move to the next node in the original list
            cur = cur.next
        
        # Connect the end of the smaller list to the beginning of the bigger list
        smaller.next = bigger_head.next
        # Ensure the end of the bigger list points to None
        bigger.next = None

        # Return the head of the new list, which is the next node after the dummy node
        return smaller_head.next