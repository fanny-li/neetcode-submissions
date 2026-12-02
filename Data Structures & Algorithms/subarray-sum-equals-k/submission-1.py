class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = { 0: 1 }
        result = 0
        currSum = 0

        for num in nums: 
            currSum += num
            diff = currSum - k

            result += prefixSums.get(diff, 0)
            prefixSums[currSum] = 1 + prefixSums.get(currSum, 0)
        
        return result