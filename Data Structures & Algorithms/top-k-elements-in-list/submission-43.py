class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        buckets = [[] for i in range(len(nums) + 1)]
        for n, f in freq.items():
            buckets[f].append(n)
        
        result = []
        for i in range(len(buckets) - 1, -1, -1):
            b = buckets[i]
            for n in b:
                result.append(n)
                if len(result) == k:
                    return result