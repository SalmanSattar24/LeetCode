# # 25 - Reverse Nodes in k-Group
#
# Difficulty: Hard
#
# Given the head of a linked list, reverse the nodes of the list k at a time, and
# return the modified list.
#
# k is a positive integer and is less than or equal to the length of the linked
# list. If the number of nodes is not a multiple of k then left-out nodes, in the
# end, should remain as it is.
#
# You may not alter the values in the list's nodes, only nodes themselves may be
# changed.
#
#
# Example 1:
#
#
# Input: head = [1,2,3,4,5], k = 2 Output: [2,1,4,3,5]
#
#
# Example 2:
#
#
# Input: head = [1,2,3,4,5], k = 3 Output: [3,2,1,4,5]
#
#
#
# Constraints:
#
#
# The number of nodes in the list is n. 1 <= k <= n <= 5000 0 <= Node.val <= 1000
#
#
#
# Follow-up: Can you solve the problem in O(1) extra memory space?

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """
        Reverse nodes in k-group chunks
        Time: O(n) where n is number of nodes
        Space: O(1) since only using pointers
        """
        def getKth(curr: ListNode, k: int) -> Optional[ListNode]:
            """
            Helper function to get kth node from current position
            Returns None if k nodes don't exist from curr
            """
            # Traverse k nodes forward
            while curr and k > 0:
                curr = curr.next
                k -= 1
            return curr
        
        # Create dummy node to handle edge cases
        dummy = ListNode(0, head)
        
        # Points to node before current group
        prev_group_tail = dummy

        # Process groups until we can't find k more nodes
        while True:
            # Find kth node of current group
            kth = getKth(prev_group_tail, k)
            
            # Not enough nodes for a full group
            if not kth:
                break
                
            # Save start of next group
            next_group = kth.next

            # Reverse current group:
            # curr - node being processed
            # prev - node that curr should point to
            curr = prev_group_tail.next  # First node of current group
            prev = kth.next              # First node of next group

            # Reverse links until we reach next group
            while curr != next_group:
                # Save next node
                nxt = curr.next
                # Reverse current node's pointer
                curr.next = prev
                # Move prev and curr forward
                prev = curr
                curr = nxt
            
            # Connect reversed group:
            # Save tail of reversed group (was head before reversal)
            reversed_tail = prev_group_tail.next
            # Point previous group to new head (kth node)
            prev_group_tail.next = kth
            # Update prev_group_tail for next iteration
            prev_group_tail = reversed_tail
        
        return dummy.next

# Notes:
# 1. Algorithm works by:
#    - Finding kth node of each group
#    - Reversing nodes in current group
#    - Connecting reversed group back to list
#    - Moving to next group

# 2. Key pointers:
#    - prev_group_tail: points to node before current group
#    - kth: last node of current group
#    - next_group: first node of next group
#    - reversed_tail: last node of reversed group (was first node before reversal)

# 3. Edge cases handled:
#    - Empty list
#    - List shorter than k
#    - List not evenly divisible by k

# 4. Example for k=3:
# Before: 1->2->3->4->5->6->7
# After:  3->2->1->6->5->4->7

# 5. Time complexity: O(n)
#    - Each node is processed exactly once
#    - getKth function is O(k) but called n/k times

# 6. Space complexity: O(1)
#    - Only uses pointer variables
#    - No recursion or extra data structures
