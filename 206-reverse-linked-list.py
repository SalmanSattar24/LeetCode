# # 206 - Reverse Linked List
#
# Difficulty: Easy
#
# Given the head of a singly linked list, reverse the list, and return the
# reversed list.
#
#
# Example 1:
#
#
# Input: head = [1,2,3,4,5] Output: [5,4,3,2,1]
#
#
# Example 2:
#
#
# Input: head = [1,2] Output: [2,1]
#
#
# Example 3:
#
#
# Input: head = [] Output: []
#
#
#
# Constraints:
#
#
# The number of nodes in the list is the range [0, 5000]. -5000 <= Node.val <=
# 5000
#
#
#
# Follow up: A linked list can be reversed either iteratively or recursively.
# Could you implement both?

# Definition for singly-linked list node
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val      # Value stored in the node
#         self.next = None    # Reference to next node

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Base cases:
        # 1. If list is empty (head is None)
        # 2. If list has only one node (head.next is None)
        if not head or not head.next:
            return head

        # Recursive case:
        # 1. First recursively reverse the rest of the list
        # 2. For example, if list is 1->2->3->4->None
        #    First get 4->3->2->None with 1->2 still unchanged
        rev_head = self.reverseList(head.next)

        # After recursive call returns:
        # 1. head.next is pointing to the next node
        # 2. We want next node to point back to current head
        # 3. For example: 1->2<-3<-4
        #    We make 2->next point to 1
        head.next.next = head

        # Break the forward link to avoid cycles
        # 1. Set current node's next to None
        # 2. For example: null<-1<-2<-3<-4
        head.next = None

        # Return the new head of reversed list
        # This is the last node of original list
        return rev_head