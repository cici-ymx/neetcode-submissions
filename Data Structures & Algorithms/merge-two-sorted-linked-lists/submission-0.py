# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() # make a node before head so dummy.next is head
        tail = dummy # moves as i build
        while list1 and list2: 
            if list1.val <= list2.val:
               tail.next = list1
               tail = tail.next
               list1 = list1.next
            else: # list1.val > liste.val
                tail.next = list2
                tail = tail.next
                list2 = list2.next
        tail.next = list1 or list2
        return dummy.next