# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None

        # 1. Find the length of the linked list
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1

        # 1.1 normalize k
        k = k % length
        if k == 0:
            # no rotations required
            return head


        # 2. Find out the last node after rotation as well as the head node after rotation
        prev, curr = None, head
        move = length - k
        while move > 0:
            prev = curr
            curr = curr.next
            move -= 1

        # prev will be the last node after rotation
        # curr will be the head node after rotation
        # break this connection
        prev.next = None
        new_head = curr

        # 3. We have two list we want to attach, find the last node of the new_head and attach head to it
        last_node = new_head
        while last_node.next:
            last_node = last_node.next
        
        last_node.next = head

        return new_head
