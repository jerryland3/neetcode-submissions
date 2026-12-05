class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        table = [[False]*n for _ in range(n)]
        for index in range(n):
            table[index][index] = True

        start = 0
        end = 0
        for rowIndex in range(n-2, -1, -1):
            for colIndex in range(rowIndex + 1, n):
                table[rowIndex][colIndex] = s[rowIndex] == s[colIndex] and (colIndex - rowIndex <= 2 or table[rowIndex + 1][colIndex - 1])
                if table[rowIndex][colIndex] and colIndex - rowIndex > end - start:
                    start = rowIndex
                    end = colIndex
        
        return s[start:end + 1]

"""
 i
  j
abba

  i
  j
ababd

  0 1 2 3
0 T F F T
1   T T F
2     T F
3       T

Strategy:
    dp(i, j) - wether the substring from index i to j is a palindrome
    dp(i, j) = True if dp(i+1, j-1) and s[i] == s[j] are true
    i - row index (left char)
    j - col index (right char)
    Base Cases 
        - dp(i,j) = True if i == j
        - dp(i,j) = True if j - i = 1 or if j - i = 2 and s[i] == s[j]
    
Complexity:
    - O(n^2) time for building the n x n table
    - O(n^2) aux space for the table and O(1) output space
"""