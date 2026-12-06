# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False

        slowPtr = head
        fastPtr = head

        while True:
            slowPtr = slowPtr.next
            if fastPtr.next == None or fastPtr.next.next == None:
                return False
            else:
                fastPtr = fastPtr.next.next

            if slowPtr == fastPtr:
                return True