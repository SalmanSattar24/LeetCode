# # 148 - Sort List
#
# Difficulty: Medium
#
# Given the head of a linked list, return the list after sorting it in ascending
# order.
#
#
# Example 1:
#
#
# Input: head = [4,2,1,3] Output: [1,2,3,4]
#
#
# Example 2:
#
#
# Input: head = [-1,5,3,4,0] Output: [-1,0,3,4,5]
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
# The number of nodes in the list is in the range [0, 5 * 104]. -105 <= Node.val
# <= 105
#
#
#
# Follow up: Can you sort the linked list in O(n logn) time and O(1) memory (i.e.
# constant space)?

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        
        left = head
        right = self.getMid(head)
        tmp = right.next
        right.next = None
        right = tmp

        # keep splitting until only one node is left in each left & right
        left = self.sortList(left)
        right  = self.sortList(right)

        # then compare the two nodes and merge
        return self.mergeList(left, right)

    # the getMid func
    def getMid(self, head):
        fast, slow = head.next, head
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow
    
    # the mergeList func
    def mergeList(self, left, right):
        dummy = ListNode()
        tail = dummy

        while left and right:
            if right.val < left.val:
                tail.next = right
                right = right.next
            else:
                tail.next = left
                left = left.next
            tail = tail.next
    
        if left:
            tail.next = left
        if right:
            tail.next = right
        
        return dummy.next
