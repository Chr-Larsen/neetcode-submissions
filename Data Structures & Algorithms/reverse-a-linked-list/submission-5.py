# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        if head:
            nextNode = head.next
        else:
            return None
        head.next = None
        prevNode = node
        node = nextNode
        while node is not None:
            nextNode = node.next
            node.next = prevNode
            prevNode = node
            node = nextNode
        head = prevNode
        return head