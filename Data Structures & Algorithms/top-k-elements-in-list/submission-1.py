class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        buckets = []
        for _ in range(len(nums) + 1):
            buckets.append([]) # make default buckets
        
        # fill buckets in
        for num, frequency in count.items():
            buckets[frequency].append(num)

        answer = []
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                answer.append(num)
            if len(answer) == k:
                return answer
# dec 24