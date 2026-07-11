# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None

        while len(lists) > 1:
            mergedList = []
            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i + 1] if i + 1 < len(lists) else None
                mergedList.append(self.mergeTwoLists(list1, list2))
            lists = mergedList

        return lists[0]


    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None):
        if not list1:
            return list2
        if not list2:
            return list1

        root = ListNode()
        head = root

        while list1 and list2:
            if list1.val <= list2.val:
                head.next = list1
                list1 = list1.next
            else:
                head.next = list2
                list2 = list2.next
            head = head.next

        while list1:
            head.next = list1
            list1 = list1.next
            head = head.next

        while list2:
            head.next = list2
            list2 = list2.next
            head = head.next
        
        return root.next