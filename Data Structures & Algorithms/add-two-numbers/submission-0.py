# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() # need dummy bc makin ga new list
        tail = dummy
        carry = 0

        while l1 or l2 or carry: # keep going if there's anything left to add
            total = carry # start this column with what was carried over
            if l1:
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next
            
            tail.next = ListNode(total % 10) # make a node w the last digit & attach
            tail = tail.next # move that to the new end
            carry = total // 10 # save the 1 (or 0) for the next column

        return dummy.next # answer starts after fake node

