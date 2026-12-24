class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        l, r = 0, 0
        while r < len(s):
            l = r
            while s[r] != "#":
                r += 1
            length = int(s[l:r])
            word = s[(r + 1):(r + length + 1)]
            result.append(word)
            r += length + 1
        return result