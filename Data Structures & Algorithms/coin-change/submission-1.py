class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        
        def minCoin(amt: int, lookUp: dict) -> int:
            if amt == 0:
                return 0
            if amt < 0:
                return None
            if amt in lookUp:
                return lookUp[amt]
            
            minimumCoin = float('inf')
            for coin in coins:
                numberCoin = minCoin(amt - coin, lookUp)
                if numberCoin is not None:
                    lookUp[amt - coin] = numberCoin
                    minimumCoin = min(numberCoin + 1, minimumCoin)
                else:
                    lookUp[amt - coin] = None

            if minimumCoin == float('inf'):
                return None
            return minimumCoin
        
        result = minCoin(amount, {})
        if result:
            return result
        return -1
"""
1 5 10

                                12
                1                5                    10
                                                1      5      10
                                             1  5  10    

12 - 10 = 2
2 - 1 = 1
2 - 1 = 1


Given a list of coins where coins[i] reoresent the amount value of coin i
Also given a target value (int)

return the fewest numbers of coins that you need to make up the exact target amount, if not possible, then return -1

Assume have unlimited numbers of each coin
------------------------

3 6 10
target = 12

                            12
        3                   6                     10
    3   6  10           3   6   10             3  6  10

Edge Case:
    if targetValue == 0 initally, then return 0 as the final solution

Base case:
    - if targetValue == 0: return 0
    - if targetValue < 0: return -1 (invalid path)

minCoin(i) - The minimum number of coins for target value i
minCoin(i) = min(minCoin(j)) + 1: where j is the target value for going into each path

Complexity:
    - O(n^(t)) time, where n is the size of coins and t is the depth of the tree
    - O(t) where t is the depth of tree
    - t will depend on both the coins input and target value input, this is unique for each inputs
"""
        