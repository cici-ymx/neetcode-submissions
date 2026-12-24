class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = {}
        for word in strs:
            count = {}
            for c in word:
                count[c] = count.get(c, 0) + 1
            code = tuple(sorted(count.items()))
            answer.setdefault(code, []).append(word)
        return list(answer.values())