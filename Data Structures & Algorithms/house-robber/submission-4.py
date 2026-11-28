from collections import deque
class Solution:
    def rob(self, nums: List[int]) -> int:
        queue = deque([0, 0])
        for index in range(len(nums)):
            queue.append(max(queue[1], queue[0] + nums[index]))
            queue.popleft()
        
        return queue[1]
            


"""
nums[i] - amount of money at house i
House are organized in linear fasion
Cannot rob two adjacent house

Return the maximum amount of money we can rob without alerting
-------------------------------------

2 1 1 2

 

[2 3]

Strategy:
    - dp(n) the maximum amount of money we can rob up to house n
    - base case of n < 1
    - At house n, we decide if we should rob previous house or current house for max profit
      dp(n) = max(dp(n-1), dp(n-2) + nums[n])
    - Using bottom up, we only need previous two state information

Complexity:
    - O(n) time since we need to loop through the input once
    - O(1) aux space for the previous two state
"""