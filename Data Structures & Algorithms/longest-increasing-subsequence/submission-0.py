class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        result = 1
        states = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            longest = 1
            for j in range(i + 1, len(nums), 1):
                if nums[j] > nums[i] and states[j] >= longest:
                    longest = states[j] + 1
            states[i] = longest
            result = max(result, longest)
        return result
"""
Given:
    - integer array nums
Return:
    - length (int) of the longest strictly increasing subsequence

subsequence is a derivative of the original sequence by deleting some or no elements without
changing the order of reminaing elements
--------------------

            n
9 1 4 2 3 3 7

      i         j
1 2 3 4 0 1 2 7 8
1 1 1 3 5 4 3 2 1
longest = 3
result = 5

Strategy:
    dp(n) - the longest increasing subsequence starting fron index n
    At dp(n) we need to search for the longest subsequence from index j to end and where
    nums[j] > nums[n] and j > n
    This mean we start from the end of nums and loop toward the beginning
    At the end, we need to search through our subsequence list to find the longest

Complexity:
    O(n^2) time since we need to loop through nums from i + 1 to the end for all index i.
    O(n) aux space since we need to store the longest subsequence at each index of nums.
"""