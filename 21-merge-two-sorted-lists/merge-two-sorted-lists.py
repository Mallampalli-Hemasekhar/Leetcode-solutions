# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        res=ListNode(0)
        temp=res

        while l1 and l2:
            if l1.val <= l2.val:
                temp.next=l1
                l1=l1.next
                 
            else:
                temp.next=l2
                l2=l2.next
            temp=temp.next
        temp.next=l1 if l1 else l2
        return res.next