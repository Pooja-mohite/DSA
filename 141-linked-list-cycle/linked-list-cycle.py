# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        #Create hashset.
        #Traverse the list starting from head.
        # For each node curr, check if curr is already in visited. If yes, return True.
        # else add curr to hashset and move to curr.next.
        #If curr reaches None, return False

        hashset = set()
        curr = head
        while curr is not None:
            if curr in hashset:
                return True
            hashset.add(curr)
            curr= curr.next
        return False


        """
        nodeset = set()
        currentnode = head
        if currentnode < 0:
            return False
        while currentnode:
            if currentnode in nodeset:
                return True
            else:
                nodeset.add(currentnode)
            currentnode = currentnode.next
        return False"""

        # fast and slow pointer approach
        # starts from head, slow takes 1 step and fast takes 2 steps
        # check if slow and fast at same place, then cycle exists
       


        

        