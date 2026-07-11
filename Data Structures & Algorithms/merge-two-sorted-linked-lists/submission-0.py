# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        head = dummy
        p1 = list1
        p2 = list2

        while p1 != None and p2 != None:
            if p1.val < p2.val:
                dummy.next = ListNode(p1.val)
                p1 = p1.next
            else:
                dummy.next = ListNode(p2.val)
                p2 = p2.next
            
            dummy = dummy.next

        while p1 != None:
            dummy.next = ListNode(p1.val)
            p1 = p1.next
            dummy = dummy.next

        while p2 != None:
            dummy.next = ListNode(p2.val)
            p2 = p2.next
            dummy = dummy.next

        return head.next
