# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, key):
        """
        :type head: Optional[ListNode]
        :type val: int
        :rtype: Optional[ListNode]
        """
        dump=ListNode()
        temp=dump
        c=head
        temp.next=head

        while c:
            if c.val==key:
                while c and c.val==key:
                    c=c.next
                temp.next=c
            if c and temp:
                temp=temp.next
                c=c.next
        return dump.next



        