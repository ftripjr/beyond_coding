# Doubly linked list node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class DoublyLinkedList:
    # init():
    #      Initializes an empty list.
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    # size():
    #     Returns the number of nodes in the list.
    def size(self):
        return self._size

    #     push_front(v):
    #     Adds a node with value v at the beginning of the list.
    def push_front(self, v):
        new = Node(v)
        
        if not self.head:
            self.head = self.tail = new
        else:
            new.next = self.head
            self.head.prev = new
            self.head = new
        self._size += 1

    # pop_front():
    #     Removes the node at the beginning of the list and returns its value.
    #     If the list is empty, returns None.
    def pop_front(self):
        if not self.head:
            return None
        
        val = self.head.val
        self.head = self.head.next

        if self.head:               # if the head still exists
            self.head.prev = None   # head has no prev
        else:                       # the head is None, list is empty
            self.tail = None
        self._size -= 1
        return val

    # push_back(v):
    #     Adds a node with value v at the end of the list.
    def push_back(self, v):
        new = Node(v)
        
        if not self.head:
            self.head = self.tail = new
        else:
            new.prev = self.tail
            self.tail.next = new
            self.tail = new
        self._size += 1

    # pop_back():
    #     Removes the node at the end of the list and returns its value.
    #     If the list is empty, returns None.
    def pop_back(self):
        if not self.head:
            return None
        
        val = self.tail.val
        self.tail = self.tail.prev

        if self.tail:               # if the tail still exists
            self.tail.next = None   # tail has no next
        else:                       # the tail is None, list is empty
            self.head = None
        self._size -= 1
        return val

    # contains(v):
    #     Return the first node with value v, if any, or null otherwise.
    def contains(self, v):
        cur = self.head
        while cur:
            if cur.val is v:
                return cur
            cur = cur.next
        return None

    def traverse(self):
        if not self.head:
            print("So no head?",end="")
            return None

        cur = self.head
        print("List: ",end="")

        while cur:
            print(f"{cur.val}<->",end="")
            cur = cur.next
        print("EOL")

def main():
    list = DoublyLinkedList()
    list.push_front(1)              # List is now: 1
    list.push_front(2)              # List is now: 2<->1
    list.push_back(3)               # List is now: 2<->1<->3
    list.contains(2)                # Returns node with value 2
    list.contains(4)                # Returns None (value not found)
    print(f"Size: {list.size()}")   # Returns 3
    list.pop_front()                # Returns 2, list is now: 1<->3
    list.pop_back()                 # Returns 3, list is now: 1
    list.traverse()

    del list        # list deleted

    list = DoublyLinkedList()
    list.pop_front()    # Returns None (empty list)
    list.pop_back()     # Returns None (empty list)
    list.size()         # Returns 0
    list.traverse()


main()
