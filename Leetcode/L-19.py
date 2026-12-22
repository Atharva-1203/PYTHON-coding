# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        if head == None:
            return head

        temp = head
        count = 0

        while temp:
            count += 1
            temp = temp.next

        if n == 0:
            return head

        if n == count:
            return head.next


        pos = count - n
        t = head

        while pos != 1:
            t = t.next
            pos -= 1

        t.next = t.next.next

        return head

        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        