# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        #Brute force
        # take one empty list, and store the head in temp variable, then while temp != null, add data in empty list...then reverse that list and return head
        """empl = []
        temp = head
        while temp:
            empl.append(temp.val)
            temp = temp.next
        empl.reverse()
        temp = head
        i = 0
        while temp:
            temp.val = empl[i]
            i = i+1
            temp= temp.next
        return head"""

        if head is None or head.next is None:
            return head
        new_head = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return new_head
        

       



     
        