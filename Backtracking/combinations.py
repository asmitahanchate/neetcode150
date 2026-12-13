# Combinations (LeetCode 77) - Medium  [not in NeetCode 150]
#
# Approach (active): backtracking template. Answer = a path of length k,
# so save it when len(path) == k. Constraint: only add a number bigger than
# the last one (num <= path[-1] -> continue), so no reuse and each
# combination is built once, in increasing order. Same check as Subsets.
# Note: the base case has no return, so after saving a length-k path the
# loop keeps building longer paths (k+1, k+2, ...) that are never saved.
# Still correct, just extra work; adding `return` after the append stops it.
#
# Time:  O(k * C(n, k)) with the return (C(n, k) combinations, each copied
#        in O(k)); without it the search explores up to 2^n paths
# Space: O(k) path / recursion depth (not counting the output)
#
# Approach (commented out): include/exclude with index i; save when
# len == k, stop when i > n.

from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # result = []
        # combinations = []
        # # i is in range(1...n)
        # def helper(i):
        #     # Base case 
        #     if len(combinations) == k:
        #         result.append(combinations.copy())
        #         return
        #     if i > n:
        #         return
        #     # To include i 
        #     combinations.append(i)
        #     helper(i+1)
        #     # To not include i 
        #     combinations.pop()
        #     helper(i+1)
        # helper(1)
        # return result

        # # Time complexity - O(k. 2^n) because k values and 2^n combinations
        # # Space complexity - O(k)


        result = []
        def backtrack(path):
            # Base case
            if len(path) == k:
                result.append(path[:])
            for num in range(1,n+1):
                if path and num <= path[-1]:
                    continue
                path.append(num)
                backtrack(path)
                path.pop()

        backtrack([])
        return result
