import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int) 
        freq = [[] for i in range(len(nums) + 1)]
        res = []

        for num in nums: 
            count[num] += 1
        
        for key, val in count.items():
            freq[val].append(key)
        
        for i in range(len(freq) - 1, -1, -1):
            if not freq[i]:
                continue
            for j in freq[i]: 
                res.append(j)
                if len(res) == k: 
                    return res