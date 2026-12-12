class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        prefixSum = {0 : 1}

        currSum = 0

        for num in nums: 
            currSum += num
            diff = currSum - k
            
            count += prefixSum.get(diff, 0) # if diff is in the prefixsum, add to count, else 0
            prefixSum[currSum] = 1 + prefixSum.get(currSum, 0) # add the currSum to the prefixsum, if it doesn't exist, 1, else add 1 to cur val
        return count