class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        totalSum = sum(nums)
        if totalSum % 2 != 0:
            return False

        searchSum = totalSum // 2
        subsetSum = set()
        for num in nums:
            if subsetSum:
                for sumValue in subsetSum.copy():
                    newSum = sumValue + num
                    if newSum == searchSum:
                        return True
                    subsetSum.add(newSum)
            if num == searchSum:
                return True
            subsetSum.add(num)
        return False
""" 
Given:
    - an array of positive int (nums)

Return:
    - a bool indicating if the list can be partitioned into two subset, subset1 and subset2 where 
      sum(subset1) == sum(subset2). true if so, else false.
-------------------------------

1 2 3 4
True [2 3] [1 4]


subset1 and subset2 are a set of indicies from original input

The utimate goal is to determine if dp(len(nums) - 1) can be split into equal subset
dp(n) - wether input from index 0 to index n can be split into equal subset
      - need previous total sum
      - need current num -> nums[n]
      - need to know all possible split sum and check if any equals (prevSum + nums[n])/2

dp(0) - sum = 1,  paritions: [1]
dp(1) - sum = 3,  paritions: [1] [2]         | [1 2] 
do(2) - aum = 6,  paritions: [1] [2] [3]     | [1 2] [1 3] [2 3]                   | [1 2 3]
dp(3) - sum = 10, paritions: [1] [2] [3] [4] | [1 2] [1 3] [2 3] [1 4] [2 4] [3 4] | [1 2 3] [1 2 4] [1 3 4] [2 3 4] | [1 2 3 4]
"""