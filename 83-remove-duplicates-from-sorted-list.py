# # 83 - Remove Duplicates from Sorted List
#
# Difficulty: Easy
#
# Given the head of a sorted linked list, delete all duplicates such that each
# element appears only once. Return the linked list sorted as well.
#
#
# Example 1:
#
#
# Input: head = [1,1,2] Output: [1,2]
#
#
# Example 2:
#
#
# Input: head = [1,1,2,3,3] Output: [1,2,3]
#
#
#
# Constraints:
#
#
# The number of nodes in the list is in the range [0, 300]. -100 <= Node.val <=
# 100 The list is guaranteed to be sorted in ascending order.
#

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Handle empty list case
        if not head:
            return None

        # Start with first node
        cur = head  # Current pointer

        # Traverse while we have next node
        while cur.next:
            # Check if current node equals next node
            if cur.val == cur.next.val:
                # Skip duplicate by updating pointer
                # cur -> cur.next -> cur.next.next
                # becomes: cur -> cur.next.next
                cur.next = cur.next.next
            
            else:
                # Move to next node if no duplicate
                cur = cur.next
        
        # Return head of modified list
        return head