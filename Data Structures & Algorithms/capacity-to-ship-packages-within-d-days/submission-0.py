class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        l, r = max(weights), sum(weights)
        res = r

        def shipsWithinDays(capacity):
            ships, currCap = 1, capacity
            for w in weights: 
                if currCap - w < 0: 
                    ships += 1
                    if ships > days: 
                        return False
                    currCap = capacity
                
                currCap -= w
            return True
        

        while l <= r: 
            cap = (l + r) // 2
            if shipsWithinDays(cap):
                res = min(res, cap)
                r = cap - 1
            else: 
                l = cap + 1
        return res

        