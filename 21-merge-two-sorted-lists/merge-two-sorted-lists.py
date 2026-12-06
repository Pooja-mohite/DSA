# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        #brute force

        """if not list1:
            return list2
        if not list2:
            return list1
        values = []
        curr1 = list1
        curr2 = list2
        while curr1:
            values.append(curr1.val)
            curr1 = curr1.next
        while curr2:
            values.append(curr2.val)
            curr2 = curr2.next
        values.sort()
        tail = list1
        while tail.next:
            tail = tail.next
        tail.next = list2

        curr = list1
        for value in values:
            curr.val = value
            curr = curr.next
        return list1"""

        # optimized = Two-Pointer In-Place Merge
        #Pick the smaller starting node between list1 and list2 to be your new head.
        #Use a curr pointer to build the merged list. At each step, compare list1.val and list2.val, point curr.next to the smaller node, and advance that list's pointer.
        # Once either list1 or list2 reaches None, attach the remaining portion of the other list to curr.next

        if not list1:
            return list2
        if not list2:
            return list1
        if list1.val <= list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next
        curr = head
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        curr.next = list1 
        if list1 is not None:
            curr.next = list1
        else:
            curr.next = list2
        return head



    
        
            

















