def compress_array(arr):
    stack = []
    for num in arr:
        while stack and stack[-1] == num:
            num += stack.pop()
        stack.append(num)
    return stack

def main():
    # Example 1: 
    arr = [8, 4, 2, 2, 2, 4]
    print(compress_array(arr))
    # Output: [16, 2, 4].
    # The steps are [8, 4, 2, 2, 2, 4] -> [8, 4, 4, 2, 4] -> [8, 8, 2, 4] -> [16, 2, 4]

    # Example 2: 
    arr2 = [4, 4, 4, 4]
    print(compress_array(arr2))
    # Output: [16]
    # The steps are [4, 4, 4, 4] -> [8, 4, 4] -> [8, 8] -> [16]

    # Example 3: 
    arr3 = [1, 2, 3, 4]
    print(compress_array(arr3))
    # Output: [1, 2, 3, 4] 

main()