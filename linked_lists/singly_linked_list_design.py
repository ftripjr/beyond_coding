# Singly Linked List Node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

# Singly Linked List 
class SinglyLinkedList:
    # init():
    #      Initializes an empty list.
    def __init__(self):
        self.head = None
        self._size = 0
   
    # size():
    #     Returns the number of nodes in the list.
    def size(self):
        return self._size

    # push_front(v):
    #     Adds a node with value v at the beginning of the list.
    def push_front(self, v):
        new_head = Node(val=v)
        new_head.next = self.head
        self.head = new_head
        self._size += 1

    # pop_front():
    def pop_front(self):
        # If the list is empty, returns None.
        if self.head is None:
            return None
        
        # Removes the node at the beginning of the list and returns its value.
        val = self.head.val    
        self.head = self.head.next
        self._size -= 1
        return val

    # push_back(v):
    #     Adds a node with value v at the end of the list.
    def push_back(self, v):
        new = Node(v)
        self._size += 1

        if not self.head:
            self.head = new
            return
        
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new

    # pop_back():
    def pop_back(self):
        # If the list is empty, returns None.
        if not self.head:
            return None

        self._size -= 1
        
        # Removes the node at the end of the list and returns its value.
        # if the list only has the head
        if not self.head.next:
            val = self.head.val
            self.head = None
            return val
        
        cur = self.head
        while cur.next and cur.next.next:
            cur = cur.next 
        val = cur.next.val
        cur.next = None
        return val

    # contains(v):
    #     Return the first node with value v, if any, or null otherwise.
    def contains(self, v):      
        cur = self.head
        while cur:
            if cur.val == v:
                return cur
            cur = cur.next
        return None
    
    def traverse(self):
        if self.head is None:
            print("so no head?")
            return
        
        cur = self.head
        print("Linked List: ", end="")

        while cur:                          # equivalent to `while cur != None:``
            print(f"{cur.val} ", end="")    # print 'cur.val '
            cur = cur.next                  # move to next node
        

def main ():
    list = SinglyLinkedList()
    
    list.push_front(1)
    list.push_front(2)
    list.push_back(3)
    print(f"contains(2): {list.contains(2)}")
    print(f"contains(4): {list.contains(4)}")
    print(f'Size: {list.size()}')
    list.pop_front()
    list.pop_back()
    list.traverse()


main()