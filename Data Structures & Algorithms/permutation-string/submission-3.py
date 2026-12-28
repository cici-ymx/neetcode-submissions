class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        need = {}
        for c in s1:
            need[c] = need.get(c, 0) + 1
        
        l = 0
        window = {}
        for r in range(len(s2)):
            window[s2[r]] = window.get(s2[r], 0) + 1
            while (r - l + 1) > len(s1): # length s2 > need
                window[s2[l]] -= 1
                if window[s2[l]] == 0:
                    del window[s2[l]]
                l += 1
            if window == need:
                return True
        return False

