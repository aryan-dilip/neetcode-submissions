# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None

        # 1. Determine the size of the linked list
        size = 0
        curr = head
        while curr:
            size += 1
            curr = curr.next
        
        # 2. Remove extra cycles
        k = k % size
        if k == 0:
            # no rotation required, return original
            return head
        
        # 3. Determine where the new head is
        prev, curr = None, head
        to_root = size - k
        while curr and to_root > 0:
            prev = curr
            curr = curr.next
            to_root -= 1
        
        new_head = curr

        # 4. Detach the prev node from the new head (prevent cyclic list)
        prev.next = None

        # 5. Find the last node from the new_head, and then attach that to the old head
        prev, curr = None, new_head
        while curr:
            prev = curr
            curr = curr.next
        
        # prev is going to be my last node in the list
        prev.next = head

        # 6. return the new head
        return new_head