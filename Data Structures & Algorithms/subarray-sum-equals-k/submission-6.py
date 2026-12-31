class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = 0
        count = {0:1}
        total = 0

        for num in nums: 
            prefixSum += num
            diff = prefixSum - k
            if diff in count:
                total += count[diff]
            count[prefixSum] = 1 + count.get(prefixSum, 0)
        
        return total