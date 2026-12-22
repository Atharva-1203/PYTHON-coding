# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        if(head==None or head.next==None):
            return head
        temp=head
        prev=None
        front=temp.next
        

        while(temp):
            front=temp.next
            temp.next=prev
            prev=temp 
            temp=front
        return prev

        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
         