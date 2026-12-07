# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        #convert the linkedlist into list and then comapre list and reverse list and if they are equal return true otherwise return false

        llist = []
        curr = head
        while curr:
            llist.append(curr.val)
            curr = curr.next
        if llist == llist[::-1]:
            return True
        return False
        

        
        