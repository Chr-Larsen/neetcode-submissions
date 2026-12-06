# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = l1
        cur2 = l2
        nullHead = ListNode(0)
        curSum = nullHead
        carryOver = 0
        v1, v2 = 0, 0
        while cur1 or cur2:
            if cur1:
                v1 = cur1.val
                cur1 = cur1.next
            if cur2:
                v2 = cur2.val
                cur2 = cur2.next
            sum = v1 + v2 + carryOver
            carryOver = 0
            if sum >= 10:
                carryOver = 1
                sum -= 10
            curSum.next = ListNode(sum)
            v1, v2 = 0, 0
            curSum = curSum.next

        if carryOver == 1:
            curSum.next = ListNode(1)

        return nullHead.next