# Singly Linked List Node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
# End of Node Class

# Stacks
class Stack():
    def __init__(self):
        self.head = None
        self._size = 0
        
    # size():
    #     Returns the number of elements in the stack.
    def size(self):
        return self._size

    # empty():
    #     Returns True if the stack is empty, False otherwise.
    def empty(self):
        return self._size == 0

    
    # push(v):
    # Adds a value v at the top of the stack.
    def push(self, v):
        new = Node(v)
        self._size += 1

        if not self.head:
            self.head = new
            return
        
        # Push to the TOP
        new.next = self.head
        self.head = new

    # pop():
    #     Removes the value at the top of the stack and returns its value.
    #     If the stack is empty, returns None.
    def pop(self):
        if not self.head:
            return None
        
        val = self.head.val         # get the top value
        self.head = self.head.next  # change the head
        self._size -= 1
        return val                  

    # peek():
    #     Returns the value at the top of the stack without removing it.
    #     If the stack is empty, returns None.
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
# End of Stack Class

def main():
    # Example 1:
    stack = Stack()
    stack.push(1)                       # Stack is now: 1
    stack.push(2)                       # Stack is now: 1->2
    stack.push(3)                       # Stack is now: 1->2->3
    print(f"peek: {stack.peek()}")      # Returns 3
    print(f"size: {stack.size()}")      # Returns 3
    print(f"empty: {stack.empty()}")    # Returns False
    stack.traverse()                    
    stack.pop()                         # Returns 3, stack is now: 2->1
    stack.pop()                         # Returns 2, stack is now: 1
    stack.pop()                         # Returns 1, stack is now empty
    print(f"empty: {stack.empty()}")    # Returns True
    stack.traverse()

    del stack       # delete the stack

    # Example 2:
    stack = Stack()
    stack.pop()      # Returns None (empty stack)
    print(f"peek: {stack.peek()}")     # Returns None (empty stack)
    print(f"size: {stack.size()}")     # Returns 0
    print(f"empty: {stack.empty()}")    # Returns True
    stack.traverse()

main() 