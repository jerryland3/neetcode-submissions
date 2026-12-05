class Solution:
    def countSubstrings(self, s: str) -> int:
        palindromeCount = 0
        for index in range(len(s)):
            palindromeCount += self.checkPalindrome(s, index, index)
            palindromeCount += self.checkPalindrome(s, index, index + 1)
        
        return palindromeCount
        
    def checkPalindrome(self, s: str, left: int, right: int) -> int:
        palinCount = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            palinCount += 1
            left -= 1
            right += 1
        return palinCount



"""
give string s

Return the number of substrings within s that are palindromes.
----------------
      l
       r
       i
s = "abc"
count = 2

      l
       r
      i
s = aaa
res = 6


Strategy:
    - Brute force appraoch of checking every substring would work but its O(n^3)
    - Can use the same two pointer approach and just increment palindrome count. This is an efficient approach

Complexity:
    - O(n^2) time with two pointer approach because we go through the string once and each check is also O(n)
    - O(1) aux and output space with two pointer apporach


"""
        