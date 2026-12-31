class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.strip()
        n=len(s)
        c=0
        for i in range(n-1,-1,-1):
            
            if s[i]==" ":
                break
            c+=1  
        return c
