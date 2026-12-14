import heapq
class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        flowers.sort()

        hashTable = {}
        minHeap = []
        peopleSet = sorted(set(people))
        index = 0
        for pep in peopleSet:
            while index < len(flowers) and flowers[index][0] <= pep:
                heapq.heappush(minHeap, flowers[index][1])
                index += 1
            
            while minHeap and minHeap[0] < pep:
                heapq.heappop(minHeap)
            hashTable[pep] = len(minHeap)
        
        result = []
        for pep in people:
            result.append(hashTable[pep])
        return result


"""
flower[i] - [start end] is an interval where is flower blooming from start to end
people[j] - arrival time of person j.

Return a list where index j counts the flowers in blooming at  person j arrival moment.
---------------------------

  -----
      -----
            -
1 2 3 4 5 6 7
      *   * *

How do we tell if a visit point is contained in the interval?
    - start <= point and end >= point
    - pop min heap if end < point
    - use heap count as the number of flowers in bloom for that person

flowers = [[2 4] [4 6] [7 7]]
people = [1 4 6 7]
heap = [7]

{1: 0
 4: 2
 6: 1
 6: 1}

Strategy:
    - sort both flowers (start) and people. Neet to turn people into a set since there are repeats
    - go through the people list and then through the flowers intervals
    - put all flowers that have a start before the people time into a min heap start <= people[i]
    - organize the min heap by end value of the interval

Complexity:
    - O(plog(p)) for sorting people and O(flog(f)) for sorting flowers. O(log(f)) for each push and pop from min heap.
      Will do this at most f times for each push and pop operation 
    - O(p + f) aux space for sorted lists O(f) aux space for heap. O(p) output space
"""
