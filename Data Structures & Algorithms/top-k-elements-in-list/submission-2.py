import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums: #count frequency into hashmap
            count[num] += 1
        for num, ct in count.items(): #freq list at the index will be all nums that have the same freq
            freq[ct].append(num)
        
        freq = freq[::-1]
        result = []
        for i in range(len(freq) - 1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result
        

        