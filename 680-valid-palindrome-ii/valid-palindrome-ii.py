def ispalindrome(s,i,j):
    while i<j:
        if s[i]!=s[j]:
            return False
        i+=1
        j-=1
    return True
class Solution:
    def validPalindrome(self, s: str) -> bool:
        i=0
        j=len(s)-1
        while i<j:
            if s[i]!=s[j]:
                if ispalindrome(s,i+1,j):
                    return True
                elif ispalindrome(s,i,j-1):
                    return True
                else:
                    return False
            i+=1
            j-=1
        return True