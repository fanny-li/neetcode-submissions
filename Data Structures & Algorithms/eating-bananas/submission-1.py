class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        def getTotalHrs(piles: List[int], k: int) -> int: 
            sum = 0

            for b in piles: 
                q, r = divmod(b, k)
                if q == 0: 
                    sum += 1
                else: 
                    sum += q
                    if r > 0:
                        sum += 1
            return sum
        
        l, r = 1, max(piles)
        res = r

        while l <= r: 
            k = (l + r) // 2

            if getTotalHrs(piles, k) <= h: 
                res = k
                r = k - 1
            else: 
                l = k + 1
        return res

            
