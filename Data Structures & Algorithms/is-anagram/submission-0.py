class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}

        for c in s: # can loop over a string like a list
            count_s[c] = count_s.get(c, 0) # [c] -> key of c
            count_s[c] += 1 # adds one to the count of the letter c
        for c in t:
            count_t[c] = count_t.get(c, 0)
            count_t[c] += 1

        return count_s == count_t