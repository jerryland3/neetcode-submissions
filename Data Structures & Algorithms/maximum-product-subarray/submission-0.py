class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProduct = nums[0]
        dpMax = 1
        dpMin = 1
        for num in nums:
            temp = max(dpMax * num, dpMin * num, num)
            dpMin = min(dpMax * num, dpMin * num, num)
            dpMax = temp
            maxProduct = max(dpMax, maxProduct)
        return maxProduct

"""
Given an integer array nums
Find the subarray with the largest product, return the product
--------------------

       i
2 4 -3 5

maxPro = 8
temp = 5
dpMax = -3
dpMin = -24 * 5


dp(i) - represent the largest product and smallest product of any sublist ending at index i
dp(i)max = max(nums[i] * dp(i-1)max, nums[i] * dp(i-1)min, nums[i])
dp(i)min = min(nums[i] * dp(i-1)max, nums[i] * dp(i-1)min, nums[i])

Complexity:
    - O(n) time since we loop through the list once
    - O(1) aux space since we only keep max and min values from previous state. Also, O(1) 
      output space
"""
        