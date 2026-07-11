# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 0 -> 1 -> 2 -> 3
# p -> c -> n
# p <- c    n
#      p    c -> n
#      p <- c    n

# 0 <- 1    2 -> 3
# 0 <- 1 <- 2    3
# 0 <- 1 <- 2 <- 3

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        prev_node = head
        curr_node = prev_node.next
        head.next = None
        if not curr_node:
            return prev_node

        next_node = curr_node.next
        if not next_node:
            curr_node.next = prev_node
            return curr_node

        while curr_node != None:
            curr_node.next = prev_node

            prev_node = curr_node
            curr_node = next_node
            if next_node:
                next_node = next_node.next
        
        return prev_node

        
        