class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} # key = num, value = frequency
        for n in nums:
            count[n] = count.get(n, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, frequency in count.items():
            buckets[frequency].append(num)

        result = []
        for i in range(len(nums), 0, -1):
            for num in buckets[i]: # starts from highest i (frequency)
                result.append(num)
                if len(result) == k:
                    return result