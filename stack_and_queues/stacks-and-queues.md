# Stacks and Queues

Stack - a linear data structure which permits data access through a Last-In First-Out pattern.

Stack Operations and Worst Case Runtime
|Stack Operation	|Worst Case Runtime (O(n))|
|-----------------|-------------------------------|
| push(value)	| O(1)|
| pop()	| O(1)|
| peek()	| O(1)|
| size()	| O(1)|

Queue - a linear data structure which permits data access through a First-In First-Out pattern.

Queue Operations and Worst Case Runtime
|Queue Operation	|Worst Case Runtime (O(n))|
|-----------------|-------------------------------|
|push(value)|	O(1)|
|pop()|	O(1)|
|peek()|	O(1)|
|size()|	O(1)|

The main drawbacks of stacks and queues are the data access that is deeper in the stack or queue. These structures are more restrictive in how they access deeper elements.

## Implementation

Stacks have two implementations: a dynamic-array version and a linked list version.

Queues can be implemented using linked lists. A common mistake is not knowing that queues cannot be implemented in a dynamic array because of the **FIFO access pattern**.

Commonly missed edge cases for stacks and queues 
	- Empty Stacks/Queue - You can't pop or peek on an empty stack/queue. Make sure the structure exists.
	- Abandoned Elements - Don't forget to handle 

Stacks are often used for questions involving balancing parentheses brackets.

TRIGGER THINKING
Stacks triggers - right to left combinations/transformations; undo/redo actions; balanced parentheses. Brackets like (), [], {} and <>.





Problem Set and Solutions

Problem 1 - Compress Array
Given an array of integers, arr, a compress operation finds the first pair of consecutive equal numbers and combines them into their sum. If there are no consecutive equal numbers, the array is considered fully compressed. Your goal is to repeatedly compress the array until it is fully compressed.

Here is an example of a compress operation:



Solution
First, we need to know the compression order for the array. If we start from the beginning of the array and compress as we progress, then we know we are compressing to the left. Merging pairs that are not the leftmost pair can lead to an incorrect answer. This is a clarification that you must ask the person giving you the problem. 

We can use a stack to add the array elements from left to right. Whenever we push an element from the array to the stack, we can check if it triggers any combinations. Can a chain of combinations be triggered? In this case, yes. Compressions are triggered whenever the element being added to the stack and the top of the stack are the same. If the compressed number then matches the next element underneath it, we compress again. This means that the compressions should be nested in the traversal of the array. This nested compression improves the runtime by not forcing a complete loop of just one compression at a time and potentially having to start from the beginning after full checks.

In this example, we start with the following list 
8 4 2 2 2 4

The first compression changes this list to be
8 4 4 2 4

The next compression is
8 8 2 4

Followed by this compression
16 2 4

Which is our final list.

We were able to perform a "3x combo compression" with this test case.

The way we would program this solution is as follows.

Pseudocode

function compress_array(array[int] arr)
	Stack -> an empty dynamic array
	For each element in arr
		While the stack is not empty AND the top of the stack is equal to element
			element = itself + popped element from the stack
		Add element to stack
	Return stack

Python Solution
```python
def compress_array(arr):
	stack = []
	for element in arr:
		while stack and stack[-1] == element:
			element += stack.pop()
		stack.append(element)
	return stack
```

How would we change this for compressing a specific consecutive number of elements?

Problem 2 - Compress Array By K

Given an array of integers, arr, and an integer k ≥ 2, a k-compress operation finds the first block of k consecutive equal numbers and combines them into their sum. If there are no k consecutive equal numbers, the array is considered fully k-compressed.

Here is an example of a 2-compress operation:

Compress operation example
Your goal is to repeatedly apply k-compress operations until the array is fully k-compressed.

First we know that k must be at least 2, otherwise we cannot compress. Next we know that similarly to the last problem, we are readign from left to right. The ordering of the pairs is important!

Next, we look at a more difficult concept we know that we need to keep track of both the element and the number of consecutive times it shows up in the array. 

```
function compress_k_array(array[int] arr, int k)
	Stack -> an empty dynamic array
	
	# Merge helper function 
	Function merge(int num)
		If the stack is empty or the first two elements of the stack do not equal num
			Add a tuple to the stack of number and 1
		If the 
	
	For each element in arr
		Attempt to merge the number into the stack
		
		
	Return stack
```

