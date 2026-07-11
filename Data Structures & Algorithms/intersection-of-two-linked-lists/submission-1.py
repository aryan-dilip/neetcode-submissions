# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        rootA, rootB = headA, headB

        while headA != headB:
            headA = headA.next if headA else rootB
            headB = headB.next if headB else rootA

        return headA