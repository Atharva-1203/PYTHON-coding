# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def deleteDuplicates(self, head):
        dummy = ListNode(0)
        dummy.next=head
        temp = dummy

        while temp.next and temp.next.next:
            if temp.next.val == temp.next.next.val:
                duplicate = temp.next.val

                while temp.next and temp.next.val == duplicate:
                    temp.next = temp.next.next
            else:
                temp = temp.next

        return dummy.next

        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        