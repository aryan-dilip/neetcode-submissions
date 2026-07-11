# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def reverse(node):
            prev, curr = None, node
            while curr:
                next_curr = curr.next
                curr.next = prev
                prev = curr
                curr = next_curr

            return prev
        
        # find the mid of the linked list
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow is the mid now
        # reverse the list after mid
        reversed_mid = reverse(slow.next)
        slow.next = None

        curr = head
        reversed_curr = reversed_mid

        while curr and reversed_curr:
            tmp_curr, tmp_reversed = curr.next, reversed_curr.next
            curr.next = reversed_curr
            reversed_curr.next = tmp_curr

            curr = tmp_curr
            reversed_curr = tmp_reversed

        