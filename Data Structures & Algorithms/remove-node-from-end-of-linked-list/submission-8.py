# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        curr = head
        count = 1
        while curr.next is not None:
            curr = curr.next
            count += 1
        
        if n == count:
            return head.next
        else:
            curr = head
            for i in range (count - n - 1):
                curr = curr.next
            curr.next = curr.next.next
            return head