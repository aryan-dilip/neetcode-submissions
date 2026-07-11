# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None

        size = 0
        curr = head
        while curr:
            size += 1
            curr = curr.next
        
        k = k % size
        if k == 0:
            return head

        # now, we're gonna go to the new_head and separate it out from the list
        prev, curr = None, head
        remaining = size - k
        while curr and remaining > 0:
            prev = curr
            curr = curr.next
            remaining -= 1

        # prev is the one before the new_head
        prev.next = None
        new_head = curr

        prev, curr = None, new_head
        while curr:
            prev = curr
            curr = curr.next
        prev.next = head

        return new_head