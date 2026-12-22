# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        if(head==None):
            return head
        odd=head
        even=head.next
        even_head=head.next
        while(even and even.next):
            odd.next=odd.next.next
            even.next=even.next.next

            odd=odd.next
            even=even.next
        odd.next=even_head
        return head
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        