class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data = defaultdict(int)
        for x in nums:
            data[x] += 1
        a = sorted(data.keys(), key=lambda x: data[x], reverse=True)[:k]
        return a