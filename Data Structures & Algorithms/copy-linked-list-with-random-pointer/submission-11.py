"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        nullHead = Node(0)
        curr2 = nullHead

        randomDict = {}
        randomDict[None] = None

        while curr is not None:
            tempNode = Node(curr.val, None, None)
            randomDict[curr] = tempNode
            curr2.next = tempNode
            curr2 = curr2.next
            curr = curr.next
        
        curr = head
        curr2 = nullHead.next
        while curr is not None:
            curr2.random = randomDict[curr.random]
            curr = curr.next
            curr2 = curr2.next

        return nullHead.next