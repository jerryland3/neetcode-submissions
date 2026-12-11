class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        starts = sorted(flowers, key=lambda f: f[0])
        ends = sorted(flowers, key=lambda f: f[1])
        starts = [s for s, _ in starts]
        ends = [e for _, e in ends]
        result = []
        for pep in people:
            fs = self.countBelow(starts, pep, True)
            fe = self.countBelow(ends, pep, False)
            result.append(fs - fe)
        return result
    
    def countBelow(self, arr, x, inclusive):
        lo = 0
        hi = len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] < x or (inclusive and arr[mid] == x):
                lo = mid + 1
            else:
                hi = mid
        return lo

"""
l
  r
2 4 7

    l
    r
4 6 7
flower[i] - [start end] is an interval where is flower blooming from start to end
people[j] - arrival time of person j.

Return a list where index j counts the flowers in blooming at  person j arrival moment.
---------------------------

  -----
      -----
            -
1 2 3 4 5 6 7

[2 4] [4 6] [7 7]
[1 4 6 7]

[0 2 1 1]

l
    r
  c 
2 4 7

Strategy:
    - brute force solution is check all interval for each person, but this is O(f*p).
    - What is required to know the number of flowers is at bloom when person j arrives?
        - flower start before or at person j time (fs)
        - flower end before person j time (fe)
        - number of flower in bloom = fs - fe
        - we can find this quicker than linear time if we use binary search
        - requires sorting the intervals twice O(Flog(F))

Complexity:
    - O(Flog(F)) for sorting and O(Log(F)) for binary search. Need to search P times. Thus time complexity is
      O(Flog(F)) + O(Plog(F))
    - Aux Space complexity of F for sorting both start and end intervals. O(P) output space. 
"""
