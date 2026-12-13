# Permutations (LeetCode 46) - Medium
#
# Approach (active): backtracking template. Answer = a path that uses every
# number, so save when len(path) == len(nums), then return (fixed-length
# answer). Order matters, so there is NO "bigger than last" check; the only
# constraint is no reuse: if num in path -> continue. Saving at every call
# (like Subsets) would be wrong here: partial paths aren't permutations.
#
# Time:  O(n^2 * n!) - n! permutations; each level loops n times and
#        `num in path` is O(n) (O(n * n!) with a used-set)
# Space: O(n) path / recursion depth (not counting the output)
#
# Approach (commented out): recursion - permute nums[1:], then insert
# nums[0] at every position of each smaller permutation.

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # if len(nums) == 0:
        #     return [[]] # Base case last element

        # permutations = self.permute(nums[1:])
        # result = []
        # for p in permutations:
        #     for i in range(len(p) + 1):
        #         pCopy = p.copy()
        #         pCopy.insert(i, nums[0])
        #         result.append(pCopy)
        # return result

        result = []
        def backtrack(path):
            # All orders so num <= path[-1] does not matter
            # result.append(path[:]) empty won't work so don't do this
            # Base case
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in nums:
                if num in path:
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
