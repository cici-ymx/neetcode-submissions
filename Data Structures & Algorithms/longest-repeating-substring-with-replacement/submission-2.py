class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        window = {} # num of times each letter appears; key = letter, value = frequency
        max_length = 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1
            while (r - l + 1) - max(window.values()) > k: # while the difference between
            # the length of the current window and the most frequent letter > k
                window[s[l]] -= 1 # decrease 
                l += 1
            max_length = max(max_length, r - l + 1)
        return max_length
            