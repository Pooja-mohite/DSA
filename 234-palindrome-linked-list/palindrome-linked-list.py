# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        #convert the linkedlist into list and then comapre list and reverse list and if they are equal return true otherwise return false

        """llist = []
        curr = head
        while curr:
            llist.append(curr.val)
            curr = curr.next
        if llist == llist[::-1]:
            return True
        return False"""

        #two pointers
        """llist = []
        curr= head
        while curr:
            llist.append(curr.val)
            curr = curr.next
        left = 0 
        right = len(llist)-1
        while left < right:
            if llist[left] != llist[right]:
                return False
           
            left = left+1
            right = right - 1
        return True"""

        #slow and fast
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow:
            nextt = slow.next
            slow.next = prev
            prev = slow
            slow = nextt
        left = head
        right = prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True


        

        
        