# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        
        count = 0
        curr = head
        while curr is not None:
            count += 1
            curr = curr.next

        curr = head
        half = count // 2

        for i in range(half):
            curr = curr.next
        mid = curr
        curr = curr.next
        mid.next = None

        prevNode = None
        while curr is not None:
            nextNode = curr.next
            curr.next = prevNode
            prevNode = curr
            curr = nextNode

        tail = prevNode
        curr = head
        while tail  is not None:
            tempNode1 = curr.next
            tempNode2 = tail.next
            curr.next = tail
            tail.next = tempNode1
            curr = tempNode1
            tail = tempNode2