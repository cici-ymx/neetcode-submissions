class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        count = {} # key = letter, value = num of times it appears
        max_length = 0
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            while (r - l + 1) - max(count.values()) > k: # num of letters to replace > k
                count[s[l]] -= 1 # decrease before moving l 
                l += 1
            max_length = max(max_length, r - l + 1)
        return max_length