# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() #make dummy when building new list and dont know head
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1 # temporarily adds all of list1
                tail = tail.next # moves tail up one to the node just added
                list1 = list1.next # moves list1 to next cadidate
            else:
                tail.next = list2
                tail = tail.next
                list2 = list2.next
        if list1: # more elements left in list1
            tail.next = list1
        else: # more elements left in list 2
            tail.next = list2

        return dummy.next