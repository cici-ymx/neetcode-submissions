class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        seen = set()
        l = 0
        r = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r]) # when s[r] is not in seen
            length = r - l + 1           
            max_length = max(max_length, length)
        return max_length