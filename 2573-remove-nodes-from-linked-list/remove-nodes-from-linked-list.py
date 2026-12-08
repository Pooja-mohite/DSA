# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNodes(self, head):
        # convert linkedlisr into list and check 
        """llist = []
        curr = head
        while curr:
            llist.append(curr.val)
            curr = curr.next
        newlist=[]
        for i in range(len(llist)):
            for j in range(i+1, len(llist)):
                if llist[j] > llist[i]:
                    break
            else:
                newlist.append(llist[i])
        dummy = ListNode(0)
        curr = dummy
        for val in newlist:
            curr.next = ListNode(val)
            curr = curr.next

        return dummy.next"""
        # reverse list 8,3,13,2,5.
        #delete min values 8 >3, delete 3 , 13 > (2,5) delete 2,5 and finally then reverse linked list 
        prev = None
        curr = head
        while curr:
            nextt = curr.next
            curr.next = prev
            prev = curr
            curr = nextt
        curr = prev
        max_val = curr.val
        while curr.next:
            if curr.next.val < max_val:
                curr.next = curr.next.next
            else:
                max_val = curr.next.val
                curr= curr.next
        
        curr =prev
        prev = None
        while curr:
            nextt = curr.next
            curr.next = prev
            prev = curr
            curr = nextt
        return prev




        




        