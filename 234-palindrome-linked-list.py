# # 234 - Palindrome Linked List
#
# Difficulty: Easy
#
# Given the head of a singly linked list, return true if it is a palindrome or
# false otherwise.
#
#
# Example 1:
#
#
# Input: head = [1,2,2,1] Output: true
#
#
# Example 2:
#
#
# Input: head = [1,2] Output: false
#
#
#
# Constraints:
#
#
# The number of nodes in the list is in the range [1, 105]. 0 <= Node.val <= 9
#
#
#
# Follow up: Could you do it in O(n) time and O(1) space?

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True


        # finding the middle
        dummy = ListNode(-1, head)
        fast, slow = dummy, dummy

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # splitting the list 
        second = slow.next
        prev = slow.next = None

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        # comparing each val
        first, second = head, prev
        while first and second:
            if not first.val == second.val:
                return False
            first = first.next
            second = second.next
            
        return True