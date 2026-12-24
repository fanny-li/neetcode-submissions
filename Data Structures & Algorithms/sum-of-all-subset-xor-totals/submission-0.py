class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        xorsum = 0
        path = []

        def backtrack(i):
            nonlocal xorsum
            if i == len(nums):
                xorsum += getXOR(path)
                return
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()
            backtrack(i + 1)
        
        def getXOR(path):
            xor = 0
            for num in path: 
                xor ^= num 
            return xor
        
        backtrack(0)
        return xorsum