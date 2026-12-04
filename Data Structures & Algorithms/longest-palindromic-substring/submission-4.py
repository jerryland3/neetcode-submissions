class Solution:
    def longestPalindrome(self, s: str) -> str:
        table = []
        n = len(s)
        for rowIndex in range(n):
            row = []
            for colIndex in range(n):
                if colIndex == rowIndex:
                    row.append(True)
                else:
                    row.append(False)
            table.append(row)

        longest = 1
        start = 0
        end = 0
        for rowIndex in range(n-2, -1, -1):
            for colIndex in range(rowIndex + 1, n):
                if colIndex - rowIndex <= 2:
                    table[rowIndex][colIndex] = True if s[rowIndex] == s[colIndex] else False
                    if colIndex - rowIndex + 1 > longest and table[rowIndex][colIndex]:
                        longest = colIndex - rowIndex + 1
                        start = rowIndex
                        end = colIndex
                else:
                    if table[rowIndex + 1][colIndex - 1] and s[rowIndex] == s[colIndex]:
                        table[rowIndex][colIndex] = True
                        if colIndex - rowIndex + 1 > longest:
                            longest = colIndex - rowIndex + 1
                            start = rowIndex
                            end = colIndex
                    else:
                        table[rowIndex][colIndex] = False
        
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
    Base Cases 
        - dp(i,j) = True if i == j
        - dp(i,j) = True if j - i = 1 or if j - i = 2 and s[i] == s[j]
    
Complexity:
    - O(n^2) time for building the n x n table
    - O(n^2) aux space for the table and O(1) output space
"""