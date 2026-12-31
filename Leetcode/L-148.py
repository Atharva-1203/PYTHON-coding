# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def sortList(self, head):
        temp=head
        temp_f=head
        arr=[]
        while(temp):
            arr.append(temp.val)
            temp=temp.next
        arr.sort()
        i=0
        while(temp_f):
            temp_f.val=arr[i]
            i+=1
            temp_f=temp_f.next
        return head


        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        