class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lenS1 = len(s1)
        lenS2 = len(s2)
        freq1 = {}

        if lenS1 > lenS2: 
            return False
        
        for i in range(len(s1)):
            freq1[s1[i]] = 1 + freq1.get(s1[i], 0)
        
        l, r = 0, lenS1 - 1 # window size
        while r < lenS2: 
            freq2 = {}
            substr = s2[l:r + 1]
            for i in range(l, r + 1):
                freq2[s2[i]] = 1 + freq2.get(s2[i], 0)
            
            if freq2 == freq1:
                return True
            else: 
                l += 1
                r += 1
        return False

            
