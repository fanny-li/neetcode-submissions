class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # iterate thru array O(n) time
        # keep a hashmap of the counts of current prefix sum
        # if the curr prefix sum - k is in the hashmap, then add that count to the result
        prefixSums = { 0: 1 }
        result = 0
        currSum = 0

        for num in nums: 
            currSum += num
            diff = currSum - k

            result += prefixSums.get(diff, 0)
            prefixSums[currSum] = 1 + prefixSums.get(currSum, 0)
        
        return result