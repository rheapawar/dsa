# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        p = None
        c = head
        n = head.next

        while c is not None:
            c.next = p
            p = c
            c = n
            if n is not None:
                n = n.next
        
        return p
        