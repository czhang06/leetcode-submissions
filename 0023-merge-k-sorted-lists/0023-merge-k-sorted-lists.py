import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        
        if not lists:
            return None
        step = 1

        while step < len(lists):
            for i in range(0, len(lists) - step, step * 2):
                lists[i] = self.merge(lists[i], lists[i + step])
            step *= 2
        return lists[0]

    def merge(self, l1, l2):
        a, b = l1, l2

        result = ListNode(0)
        curr = result
        while a or b:
            if a and b:
                if a.val < b.val:
                    curr.next = a
                    a = a.next
                else:
                    curr.next = b
                    b = b.next
            elif a:
                curr.next = a
                a = a.next
            elif b:
                curr.next = b
                b = b.next
            curr = curr.next
        return result.next