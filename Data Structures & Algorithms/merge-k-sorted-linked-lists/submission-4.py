import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class NodeWrapper:
    def __init__(self, node):
        self.node = node
    
    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        root = ListNode(0)
        head = root
        min_heap = []

        for lst in lists:
            if lst is not None:
                heapq.heappush(min_heap, NodeWrapper(lst))
        
        while min_heap:
            node_wrapper = heapq.heappop(min_heap)
            root.next = node_wrapper.node
            root = root.next

            if node_wrapper.node.next:
                heapq.heappush(min_heap, NodeWrapper(node_wrapper.node.next))
        
        return head.next
        
