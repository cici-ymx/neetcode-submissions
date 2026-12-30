# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        # cut the list in half
        cur = slow.next # define cur, start of second list
        slow.next = None # make the one before link to None
        prev = None
        while cur != None:
            x = cur.next
            cur.next = prev
            prev = cur
            cur = x

        # build the reordered list
        first = head
        second = prev # prev is the first node on the reversed list
        while second: # bc second is always shorter
            x, y = first.next, second.next
            first.next = second
            second.next = x
            first, second = x, y
        

