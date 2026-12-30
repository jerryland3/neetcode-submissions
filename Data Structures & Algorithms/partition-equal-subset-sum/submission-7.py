class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        totalSum = sum(nums)
        if totalSum % 2 != 0:
            return False

        searchSum = totalSum // 2
        subsetSum = set()
        for num in nums:
            for sumValue in subsetSum.copy():
                newSum = sumValue + num
                if newSum == searchSum:
                    return True
                elif newSum < searchSum:
                    subsetSum.add(newSum)
            if num < searchSum:
                subsetSum.add(num)
            elif num == searchSum:
                return True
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
dp(n) - All attainable set of subset sum that are less than totalSum/2 from index 0 to n
      - need previous total sum
      - need current num -> nums[n]
      - need to know all possible split sum and check if any equals (prevSum + nums[n])/2

dp(0) - sum = 1,  paritions: [1]
dp(1) - sum = 3,  paritions: [1] [2]         | [1 2] 
do(2) - aum = 6,  paritions: [1] [2] [3]     | [1 2] [1 3] [2 3]                   | [1 2 3]
dp(3) - sum = 10, paritions: [1] [2] [3] [4] | [1 2] [1 3] [2 3] [1 4] [2 4] [3 4] | [1 2 3] [1 2 4] [1 3 4] [2 3 4] | [1 2 3 4]

Complexity:
    - Need to go through every index value, at each index value need at most s/2 computation
      of subset sum. Thus time complexity is O(n*s) where is is size of nums and s is
      sum(nums)
    - Space complexity of O(s/2) = O(s) for storing previous subset sum that are less than
      s/2
"""