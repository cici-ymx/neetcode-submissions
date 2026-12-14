class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = ""
        for c in s:
            if c.isalnum() == True:
                s1 += c.lower()
        
        l = 0
        r = len(s1) - 1
        while r > l:
            if s1[l] != s1[r]:
                return False
            else:
                l += 1
                r -= 1
        return True 