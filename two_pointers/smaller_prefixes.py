def smaller_prefiixes(arr):
    sp, fp = 0, 0
    slow_sum, fast_sum = 0, 0
    while(fp < len(arr)):
        slow_sum += arr[sp]
        fast_sum += arr[fp] + arr[fp+1]

        if slow_sum >= fast_sum:
            return False
        sp+=1
        fp+=2
    return True

def main():
    arr = [1,1,-1,4,-2,0]
    print(f"smaller prefixes of arr: {smaller_prefiixes(arr)}")

main()