class Solution:
    def numDecodings(self, s: str) -> int:
        def dp(index: int, lookUpTable: dict) -> int:
            if index == len(s) - 1 and s[index] != '0' or index >= len(s):
                return 1
            if int(s[index]) <= 0:
                return 0
            if index in lookUpTable:
                return lookUpTable[index]

            
            if s[index] == '1' or s[index] == '2' and int(s[index + 1]) <= 6:
                lookUpTable[index] = dp(index + 1, lookUpTable) + dp(index + 2, lookUpTable)
                return lookUpTable[index]
            else:
                lookUpTable[index] = dp(index + 1, lookUpTable)
                return lookUpTable[index]
        
        return dp(0, {})


"""
Given string s containing only digits
Return the number of ways to decode it
---------

dp(3) = dp(2) + dp(1)
dp(2) = dp(1) + dp(0)
dp(1) = dp(0) + 1

4    - 4       
34   - 3 4     | 34*
234  - 2 3 4   | 23 4   | 2 34*
1234 - 1 2 3 4 | 12 3 4 | 1 23 4 

1    - 1
10   - 1 0     | 10
102  - 1 0 2   | 10 2   | 1 02 
Strategy:
    - state dp(i), the number of ways to decode from index i to the end
    - dp(i) = dp(i+1) + dp(i+2) if s[i] = 1 or s[i] = 2 and 1 <= s[i+1] <= 6
    - if the conditional statement above is not satisfied, then dp(i) = dp(i-1)
    - leading zero not allowed
    - base case
        if s[i] = 0 -> then dp(i) = 0 
        dp(end) = 1, dp(end + 1) = 1

Complexity:
    - O(2^n) time since we are trying every combination
    - O(n) aux space for recursion stack

"""