class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # O(M + N), SC: O(1)
        # find the length of both lists
        len_a, len_b = 0, 0

        cur = headA
        while cur: # O(N)
            len_a += 1
            cur = cur.next
        
        cur = headB
        while cur: # O(M)
            len_b += 1
            cur = cur.next

        diff = abs(len_a - len_b)
        # just move the longer value to headB
        if len_a > len_b:
            headA, headB = headB, headA

        while diff > 0: # O(M - N)
            headB = headB.next
            diff -= 1

        # now both headA and headB are the same distance away from last node
        while headA and headB: # O(min(M, N))
            if headA == headB:
                return headA
            headA = headA.next
            headB = headB.next

        return None