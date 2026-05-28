# Singly Linked List Node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
# End of Node Class

# Queue - 
class Queue():
    # initializer
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    # size():
    #     Returns the number of elements in the queue.
    def size(self):
        return self._size

    # empty():
    #     Returns True if the queue is empty, False otherwise.
    def empty(self):
        return not self.head

    # push(v):
    #     Adds a value v at the back of the queue.
    def push(self, v):
        new = Node(v)
        self._size += 1

        if not self.head:
            self.head = self.tail = new
            return
        
        end = self.tail
        end.next = new
        self.tail = new

    # pop():
    #     Removes the value at the front of the queue and returns its value.
    #     If the queue is empty, returns None.
    def pop(self):
        if self.empty():
            return None

        val = self.head.val
        self.head = self.head.next

        # if the list is empty (no next)
        if not self.head:
            self.tail = None
        self._size -= 1
        return val

    # peek():
    #     Returns the value at the front of the queue without removing it.
    #     If the queue is empty, returns None.
    def peek(self):
        if not self.head:
            return None
        return self.head.val

    def traverse(self):
        if not self.head:
            print("So no head?")
            return None

        cur = self.head
        while cur:
            print(f"{cur.val}->",end="")
            cur = cur.next
        print("EOL")
 # End of Queue Class

def main():
    # Example 1:
    queue = Queue()
    queue.push(1)                       # Queue is now: 1
    queue.push(2)                       # Queue is now: 2->1
    queue.push(3)                       # Queue is now: 3->2->1
    print(f"Peek: {queue.peek()}")      # Returns 1
    print(f"Size: {queue.size()}")      # Returns 3
    print(f"Empty?: {queue.empty()}")   # Returns False
    queue.traverse()
    queue.pop()                         # Returns 1, queue is now: 3->2
    queue.traverse()
    queue.pop()                         # Returns 2, queue is now: 3
    queue.traverse()
    queue.pop()                         # Returns 3, queue is now empty
    print(f"Empty?: {queue.empty()}")   # Returns True
    queue.traverse()

    del queue

    # Example 2:
    queue = Queue()
    queue.pop()      # Returns None (empty queue)
    queue.peek()     # Returns None (empty queue)
    queue.size()     # Returns 0
    queue.empty()    # Returns True
    queue.traverse()

main() 