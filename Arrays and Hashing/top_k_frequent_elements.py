# Top K Frequent Elements (LeetCode 347) - Arrays & Hashing - Medium
# Approach (re-solve): count with Counter, sort the (num, count) pairs by
# count, highest first, keep them in a dict, then take the first k keys with
# itertools.islice (stops after k keys without building the full key list).
# Time: O(n log n) - the sort dominates (counting is O(n), islice is O(k))
# Space: O(n) - the Counter and the sorted dict
# Follow-up: bucket sort (index = frequency) gives O(n); Counter.most_common(k)
# or a heap of size k gives O(n log k).
# Older version: top_k_frequent_elements_revisiting.py

from collections import Counter
from itertools import islice
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        res = Counter(nums)
        res = dict(sorted(res.items(), key = lambda item:item[1], reverse=True))
        return list(islice(res.keys(), k))
