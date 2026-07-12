# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        cur = head
        carry = 0

        while l1 and l2:
            v1 = l1.val
            v2 = l2.val

            total = v1 + v2 + carry

            carry = int(total / 10)
            cur.next = ListNode(int(total % 10))
            cur = cur.next

            l1 = l1.next
            l2 = l2.next

        while l1:
            total = l1.val + carry
            carry = int(total / 10)

            cur.next = ListNode(int(total % 10))
            cur = cur.next

            l1 = l1.next

        
        while l2:
            total = l2.val + carry
            carry = int(total / 10)

            cur.next = ListNode(int(total % 10))
            cur = cur.next

            l2 = l2.next

        if carry > 0:
            print(carry)
            cur.next = ListNode(int(carry))
            cur = cur.next

        return head.next