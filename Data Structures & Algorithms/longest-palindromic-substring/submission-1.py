class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = 0
        startIndex = 0
        endIndex = 0

        def checkPalindrome(left: int, right: int):
            while left >= 0 and right <= len(s) - 1 and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for index in range(len(s)):
            left, right = checkPalindrome(index, index)
            if right - left + 1 > longest:
                longest = right - left + 1
                startIndex = left
                endIndex = right + 1

            left, right = checkPalindrome(index, index + 1)
            if right - left + 1 > longest:
                longest = right - left + 1
                startIndex = left
                endIndex = right + 1

        return s[startIndex:endIndex]



"""
    r
   l 
abbc

Strategy:
    - At each character and in between each character, expand outward with left and right pointer until either we reach
      past an edge or the current string is no longer a palindrome
    - For the indicies starting at a character, we can expand outward starting at that index for both left and right
      pointer
    - For the indicies starting in between character, we can check that both left and right pointer are the same
      character before expanding out
    - when index is at len(s) - 1, we do not need to check the in between current index and the next index

Complexity:
    - O(n^2) time since checking palindrome is O(n) and we do this n times.
    - O(1) aux space since we do not need any additional data structure


"""