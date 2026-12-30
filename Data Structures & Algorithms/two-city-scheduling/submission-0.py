class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        diff = []
        for index, cost in enumerate(costs):
            diffTuple = (cost[1] - cost[0], index)
            diff.append(diffTuple)
        
        diff.sort()
        totalCost = 0
        for index in range(len(diff)):
            j = diff[index][1]
            if index < len(diff)//2:
                totalCost += costs[j][1]
            else:
                totalCost += costs[j][0]
        
        return totalCost
        

"""
Given:
    - Interview 2n people
    - costs is a list, cost[i] = [aCost[i], bCost[i]] where aCost[i] is cost of flying
      ith person to city a, and bCost[i] is cost for city b

Return:
    - min cost to fly every person to a city such that exactly n people arrive in each city
-------------------------------

- The number of people being interviewed is even
- There are two cities, so we can always have n people at each city
- We need to find the minimum cost two have equal people at each city

[10 20] [30 200] [400 50] [30 20]

diff = B - A, The cost saving of sending person i to A rather than B
[10 170 -350 -10]
[-350 -10 10 170]
[10 20 30 40]
"""