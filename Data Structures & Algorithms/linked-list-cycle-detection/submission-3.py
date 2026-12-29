# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head
        while fast != None and fast.next != None: # need to make sure they're not none so i can .next them
            fast = fast.next.next
            slow = slow.next
            if fast is slow:
                return True
        return False
# dec 29