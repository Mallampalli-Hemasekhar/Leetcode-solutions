# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        dum=ListNode(0)
        s=dum
        f=dum
        dum.next=head

        for i in range(n):
            f=f.next
        while f.next!=None:
            f=f.next
            s=s.next
        s.next=s.next.next
        return dum.next
        