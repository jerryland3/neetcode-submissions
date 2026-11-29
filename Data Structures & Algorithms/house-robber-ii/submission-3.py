class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        def dp(n: int, lastHouse: int, cache: dict) -> int:
            if n == lastHouse:
                return nums[lastHouse]
            if n < lastHouse:
                return 0
            if n in cache:
                return cache[n]
            
            cache[n] = max(dp(n-1, lastHouse, cache), dp(n-2, lastHouse, cache) + nums[n])
            return cache[n]
        
        path1 = dp(len(nums) - 1, 1, {})
        path2 = dp(len(nums) - 2, 0, {})
        return max(path1, path2)

            

"""
nums[i] - the amount of money we can rob from house i
houses are arranged in circle where last and first house are adjacent
cannot rob house that are adjacent

return the maximum amount of money we can rob
------------------------------------------------
0 1 2 3
1 2 3 1

                    2                                   
                1       0
            0      -1
                                
                    3
                2       1
            1     -1
                    
dp(n) = max(dp(n-1), dp(n-2) + nums[n])
dp(n) - the max profit from robbing up to house n

Strategy:
    - Use the solution from house robber I problem.
    - get max profit from robbing house 0 to lastHouse - 1
    - get max profit from robbing house 1 to lastHouse
    - compare the previous two max and return larger profit

Complexity:
    - using top down approach is O(n) time since we need to compute the maximum profit once and second time is
      still O(n) but even faster since we can using cache from first pass
    - O(n) aux space for recrusion stack and cache
"""
        