"""# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        if not head or not head.next:
            return None

        slow = fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = slow.next

        return head
        """
        
        
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        if(head==None):
            return None
        if(head.next==None):
            return None
        if(head.next.next==None):
            head.next=None
            return head
        slow=head
        fast=head
        temp=head

        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        
        slow.val=slow.next.val
        slow.next=slow.next.next
        return temp


        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        