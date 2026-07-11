# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # def __init__(self):
    #     self.starting_node = None

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        new_head = head
        if head.next:
            new_head = self.reverseList(head.next)
            head.next.next = head
        head.next = None

        return new_head

    # def _recur(self, node):
    #     # base
    #     if not node or not node.next:
    #         self.starting_node = node
    #         return

    #     # subproblem
    #     self._recur(node.next)
    #     # main
    #     node.next.next = node
    #     node.next = None