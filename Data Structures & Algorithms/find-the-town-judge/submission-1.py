class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n == 1 and trust == []: 
            return 1
            
        trusted = {} 

        for pair in trust: 
            trusted[pair[1]] = 1 + trusted.get(pair[1], 0)
            trusted[pair[0]] = -1
        
        for k,v in trusted.items():
            if v != -1 and v == n - 1:
                return k
        
        return -1