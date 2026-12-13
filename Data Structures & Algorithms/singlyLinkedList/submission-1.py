class ListNode:

    def __init__(self, val):
         self.val = val
         self.next = None

class LinkedList:

    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        count = 0
        curr = self.head
        while True:
            if curr == None:
                break
            elif count == index:
                return curr.val
            else:
                curr = curr.next
                count += 1
        return -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)
        if self.head == None:
            self.head = new_node
            return
        curr = self.head
        while True:
            if curr.next == None:
                curr.next = new_node
                break   
            else: 
                curr = curr.next     

    def remove(self, index: int) -> bool:
        # empty
        if self.head == None:
            return False
        # removing the first node
        if index == 0:
            self.head = self.head.next
            return True
        # removing another node 
        prev = self.head # target is the one after self.head
        for i in range (index - 1): # one less so target becomes None
            if prev.next == None: # target is None
                return False
            prev = prev.next
        if prev.next == None: # no more to loop through
            return False
        prev.next = prev.next.next
        return True
            
    def getValues(self) -> List[int]:
        values = []
        curr = self.head
        while True:
            if curr == None:
                break
            else: 
                values.append(curr.val)
                curr = curr.next
        return values