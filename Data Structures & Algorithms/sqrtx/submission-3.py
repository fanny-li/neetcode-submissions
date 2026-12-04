class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 1, x 
        res = l

        if x == 0: 
            return 0

        while l <= r: 
            m = (l + r) // 2
            print(m)
            if m * m > x: 
                r = m - 1
            else: 
                res = m
                l = m + 1
        
        return res