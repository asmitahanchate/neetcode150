# Kth Largest Element in a Stream (LeetCode 703) - Easy
#
# Approach: keep a MIN heap that holds only the k largest numbers seen so
# far. The smallest of those k sits at the top (self.nums[0]), and that IS
# the kth largest. __init__: heapify, then pop until only k are left.
# add: push val; if the heap has more than k, pop the smallest; return the top.
# Fixes from the first attempt: heapify works in place and returns None (so
# no "self.nums = heapify(...)"), heapify is heapq.heapify(list) not a list
# method, add must return the answer, and a max heap would need k-1 pops
# per add (re-heapifying every add would also be O(n)).
#
# Time:  __init__ O(n log n) worst case (the pops), add O(log k)
# Space: O(k)

import heapq
from typing import List


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        heapq.heapify(self.nums)              # min heap, in place (no "self.nums =")
        while len(self.nums) > k:             # keep only the k largest
            heapq.heappop(self.nums)          # remove the smallest

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)
        if len(self.nums) > self.k:
            heapq.heappop(self.nums)          # too many, so remove the smallest
        return self.nums[0]                   # the smallest of the top k = kth largest
