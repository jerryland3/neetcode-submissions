class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        def dp(index: int, lookUp: dict) -> bool:
            if index >= len(s):
                return True
            if index in lookUp:
                return lookUp[index]
            
            foundValidPath = False
            for word in wordDict:
                j = index
                match = True
                for char in word:
                    if j < len(s) and char == s[j]:
                        j += 1
                    else:
                        match = False
                        break
                if match:
                    foundValidPath = foundValidPath or dp(j, lookUp)
            
            lookUp[index] = foundValidPath
            return foundValidPath
        
        return dp(0, {})
"""
given:
    - A string s
    - A dictionary of strings named wordDict

Return true if s can be segmented into space seperated words in the dictionary
dictionary words can be reused unlimited number of times. All dictionary words are unique
--------------------

   j
applepenapple
[app, lep, en, apple]

                                applepenapple
            (app)lepenapple        lep          en          (apple)penapple
          (lep)enapple
         (en)apple
        (apple)[]


                                    aaab
                            aab             ab
                        ab      b        b
                     b


dp(i) - represent wether substring from i to end can be formed from words in wordDict (bool)

Base Case:
    - i == len(s), then the path is valid and we return true

Recursive Case:
    - match prefix of current string starting at index i aginst existing words, if they match,
      then we can traverse down the tree and the new index after the match.
      If none matches, then return false

Complexity:
    - 
"""
        