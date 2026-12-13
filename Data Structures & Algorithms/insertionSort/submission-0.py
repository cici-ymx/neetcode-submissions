# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        result = []
        for j in range (0, len(pairs)):
            i = j
            while pairs[i].key < pairs[i-1].key and i != 0:
                pairs[i], pairs[i-1] = pairs[i-1], pairs[i]
                i -= 1
            result.append(pairs.copy())
        return result