# Recursion

A **recursive function** - a function that calls itself until it reaches a base case.

- Base Case + Recursive Step = Recursive Function
- Base Case -  the condition that stops recursion. A simple solvable case of the problem that does NOT require further recursion.
- Recursive Step - the part of the recursion that breaks down into smaller subproblems, getting closer to the base case. It involves a function calling itself.

Pseudocode
```
function foo(input):
  if input == BASE_CASE:
    return DIRECT_ANSWER
  else:
    return foo(input.part1) + (input.part2)
```

### Iterative vs Recursive - Factorials

Iterative 
```python
def factorial_iter(n):
    res = 1
    for i in range():
        res *= i  
    return res	
``` 

Recursive  
```python 
def factorial_rec(n): 
    if (n == 1):
        return 1    	  
    return n * factorial_rec(n-1)  
``` 

### The call stack and Stack Overflow

The call stack is a special region in memory that stores return addresses. When a function call is executed, a stack frame is pushed to this stack add they are popped when they are completed and return addresses as needed.

Call Tree - 

#### Implementation Advice

Common Mistakes 
	- Forgotten or Incorrect Base Cases
		○ Every valid input should be correctly classified as either basae case or recursive case.
	- Recursion Does Not Make Progress
		○ Every call in the recursive case should get closer to the base case.
	- Making Unnecessary Copies
		REUSABLE IDEA - Pass indices not copies.
	- Merging Recursive Calls Incorrectly
		○ Try drawing a call tree
	- Missing return
		○ A recursive function standing alone on its own line without a return could indicate you forgot to catch the return value.

Implementation Choices

Here we just want situational awareness of trade-offs and your preference for initial practice. Later on, we'll discuss tailored advice for specific topics that require recursion, like trees, graphs, backtracking, and etc.

When should we use helper functions?
You can design your own signature in a helper function when the initial function signature is not ideal. BCtCI's preferred Python style is nesting the function inside the main driver function, meaning that parameters don't need to be passed because the nested function's scope is enclosed. (Source Codecademy - Python Certification - What Is Scope in Python and How Does It Work?) A way you could do this in C++ would be using a lambda expression inside the driver function.

Returning Values Directly vs Updating A Variable
If the output is just a numerical value, it's probably simpler to return it directly. If the output takes more than constant space, it's better to update the same variable throughout the call tree to avoid copies.

Eager vs Lazy Parameter Validation
Eager parameter validation - validate the parameters before passing them.
Lazy parameter validation - validate parameters after the recursive call. 

Both are valid and have the same runtime, but how you choose to validate may determine how many extra base cases you need to cover.

Big O Analysis of Recursive Functions

Starting Question:
How many nodes does the call tree have, as a function of the input size?

To estimate the number of nodes in the call tree, we use the following formula

The maximum number of nodes in a tree with depth d and branching factor b (where b ≥ 2) is O(bd). This is an upper bound, but may not be a tight upper bound.

In this formula: 
	- Depth of the tree, d, is the number of different levels
	- Branching factor, b, the maximum branching factor of any node. 

The total amount of work done by the algorithm is the sum of the work done at each node.

The BAD Method

If we have a recursive algorithm and we know the maximum branching factor b ≥ 2, the maximum depth, and an upper bound of O(A) for any additional work done at a particular node, we can bound the total work done by the algorithm by O(bd * A).

The BAD Acronym reminds us of the 3 variables that come up in the analysis , but also gives awareness of what factor may cause this upper bound to not be the tightest upper bound for our algorithm.

Variable	Factor	Reason the BAD method may not be tight	Example
b	Branching factor (b ≥ 2)		
d	Depth	Not all non-leaf nodes have the same maximum branching factor	Permutation based backtracking algorithms
A	Additional work for a particular node	Not all nodes do the same additional (non-recursive) work	Merge Sort

Memorize the time complexity of well-known recursive algorithms like merge sort and quicksort. For anything else, use the BAD method.

TODO - Merge Sort Big O Analysis 

Recurrence Relations

Recurrence relation - a function define din terms of itself with smaller inputs. Classic examples - Fibonacci numbers, factorials



Resusable Idea - Applying Modulo at each step

Memoization

Memoization or caching - storing terms we've computed already in a map, then checking if they are already computed before using recursion.

Fibonacci with and without memoization

Without memoization - Exponential runtime	With memoization - Linear runtime
def fib(n):	def fib(n):
    if n <= 1:	    memo = {} 
        return 1	
    return fib(n-1) + fib(n-2) 	    def rec_fib(i):
	        if i <= 1:
	            return 1
	        if I in memo:
	            return memo[i]
	                    memo[i] =  rec_fib(i-1) + 
	        return fib(n-1) + fib(n-2) 

