# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        return self._divide(lists, 0, len(lists) - 1)

    def _divide(self, lists, l, r):
        if l > r:
            return None
        if l == r:
            return lists[l]

        mid = l + (r - l) // 2
        left = self._divide(lists, l, mid)
        right = self._divide(lists, mid + 1, r)

        return self._merge(left, right)

    def _merge(self, l1, l2):
        if not l1:
            return l2
        if not l2:
            return l1

        head = ListNode()
        curr = head

        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next
        
        curr.next = l1 or l2

        return head.next
                










