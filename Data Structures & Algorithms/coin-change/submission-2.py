class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # for every amount up to amount, we will store the min amount of coins to reach that amt
        # traverse through each coin to see what is available. then we take the remainder and grab the min coin needed to reach the remainder. The min coin for this index amount = min(all the choices)
        # have to make sure that the amounts can be made, if not it should stay INF 

        minAmt = [float("inf")] * (amount + 1) 
        minAmt[0] = 0

        for i in range(1, amount + 1): 
            minCoin = [] 
            for coin in coins: 
                if coin <= i and minAmt[i - coin] != float("inf"): 
                    minCoin.append(1 + minAmt[i - coin]) 

            if minCoin:
                minAmt[i] = min(minCoin)
        
        return minAmt[amount] if minAmt[amount] != float("inf") else -1