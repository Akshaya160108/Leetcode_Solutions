class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        new=""
        for i in range(len(s)):
            if s[i].isalnum():
                new+=s[i]
        i=0
        j=len(new)-1
        while i<j:
            if new[i]!=new[j]:
                return False
            i+=1
            j-=1
        return True
