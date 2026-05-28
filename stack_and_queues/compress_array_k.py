def compress_array_k(array, k):
    stack = []

    # helper function for merging k nodes of num together
    def merge(num):
        if not stack or stack[-1][0] != num:
            stack.append([num, 1])
        elif stack[-1][1] < k - 1:
            stack[-1][1] += 1
        else:
            stack.pop()
            merge(num * k)

    for num in array:
        merge(num)
    
    res = []
    for num, count in  stack:
        for _ in range(count):
            res.append(num)
    return res    

def main():
    # Example 1: 
    arr = [1, 9, 9, 3, 3, 3, 4] 
    k = 3
    print(compress_array_k(arr, k))
    # Output: [1, 27, 4]
    # The steps are [1, 9, 9, 3, 3, 3, 4] -> [1, 9, 9, 9, 4] -> [1, 27, 4]

    # Example 2: 
    arr = [8, 4, 2, 2]
    k = 2
    print(compress_array_k(arr, k))
    # Output: [16]

    # Example 3: 
    arr = [4, 4, 4, 4]
    k = 5
    print(compress_array_k(arr, k))
    # Output: [4, 4, 4, 4]

main()