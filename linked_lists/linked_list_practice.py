# Singly linked list node
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

# add_node_to_end(head, val): 
# adds a new node to the end of a list
def add_node_to_end(head, val): 
    if head is None:
        print("add - so no head?")
        return
        
    cur = head
    while cur.next:         # equivalent to `while cur.next != None:``
        cur = cur.next      # move to the next node
    cur.next = Node(val)    # add a new node to the end of the list
# end of function

# traverse_linked_list(head):
# prints each node value in the linked list
# if no list, prints an error message
def traverse_linked_list(head):
    if head is None:
        print("traverse - so no head?")
        return
    
    cur = head
    while cur:                          # equivalent to `while cur != None:``
        print(f"{cur.val} ", end="")    # print 'cur.val '
        cur = cur.next                  # move to next node
    
    print("\nend of list")


def main():
    head = None
    traverse_linked_list(head)
    head = Node(1)
    head.next = Node(2)
    add_node_to_end(head, val=3)
    add_node_to_end(head, 21)
    add_node_to_end(head, 34)
    traverse_linked_list(head)

main()