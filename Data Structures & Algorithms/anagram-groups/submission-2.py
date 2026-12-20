class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {} # key = code, value = list of words
        for word in strs:
            count = {} # make a dictionary that counts the frequency of each letter
            for c in word:
                count[c] = count.get(c,0) + 1
            code = tuple(sorted(count.items())) # convert count into tuples
            if code not in dict:
                dict[code] = list()
            dict[code].append(word)            
        return list(dict.values())
