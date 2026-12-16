# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, hA: ListNode, hB: ListNode) -> Optional[ListNode]:
        t1=hA
        t2=hB

        while True:
            if t1==t2:
                return t1
            else:
                t1=t1.next if t1 else hB
                t2=t2.next if t2 else hA

            
