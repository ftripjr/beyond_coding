def palindrome(s):
    l, r = 0, len(s)-1
    while l < r:
        if s[l] != s[r]:
            return False
        l+=1
        r-=1
    return True

def main():
    print(f"Palindrome check for 'gamer': {palindrome("gamer")}")
    print(f"Palindrome check for 'racecar': {palindrome("racecar")}")
    print(f"Palindrome check for 'word': {palindrome("word")}")
    print(f"Palindrome check for 'oro': {palindrome("oro")}")
    

main()