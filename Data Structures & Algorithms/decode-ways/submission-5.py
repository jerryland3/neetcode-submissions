class Solution:
    def numDecodings(self, s: str) -> int:
        def ways() -> int:
            result = [1]
            for index in range(len(s) - 1, -1, -1):
                if index == len(s) - 1 and s[index] != '0':
                    result.append(1)
                elif index == len(s) - 1 and s[index] == '0':
                    result.append(0)
                elif s[index] == '1' or s[index] == "2" and int(s[index + 1]) <= 6:
                    curWays = result[0] + result[1]
                    result[0] = result[1]
                    result[1] = curWays
                elif s[index] == '0':
                    result[0] = result[1]
                    result[1] = 0
                else:
                    result[0] = result[1]
            return result[1]
        return ways()

"""
Complexity:
    O(n) time since we are looping through the input string once
    O(1) aux space as we need a list that carries previous two result. O(1) output space
"""
        