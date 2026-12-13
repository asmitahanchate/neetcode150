# Permutations II (LeetCode 47) - Medium  [not in NeetCode 150]
#
# Approach (active): same template as Permutations, but nums may contain
# duplicates, so `num in path` would be wrong (it blocks the second 1 in
# [1,1,2]). Two changes, the same tools as Subsets II without the order rule:
#   1. for num in set(nums): each value starts a branch once per level, so
#      the same permutation isn't built twice.
#   2. path.count(num) == nums.count(num) -> continue: can't use a value
#      more times than it appears. (With distinct nums this is the same as
#      `num in path`.)
# Save when len(path) == len(nums), then return.
#
# Time:  O(n^2 * n!) - up to n! permutations; .count() is O(n) per check
# Space: O(n) path / recursion depth (not counting the output)
#
# Commented out: (1) insert nums[i] at every position of the smaller
# permutations and skip copies already in result, O(n^2 * n!);
# (2) pop/insert backtracking with a per-level `seen` set to skip a value
# already tried at this position.

from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # def helper(i,nums):
        #     if i == len(nums):
        #         return [[]]
        #     result = []
        #     permutations = helper(i+1, nums)

        #     for p in permutations:
        #         for j in range(len(p) + 1):
        #             pCopy = p.copy()
        #             pCopy.insert(j, nums[i])
        #             if pCopy not in result:
        #                 result.append(pCopy)
        #     return result
        # return helper(0,nums)

        # # Time complexity - O(n^2 * n!)
        # # Space complexity - o(n * n!)
        # Backtracking

        # result = []
        # def helper(nums,output):
        #     seen = set()
        #     if len(nums) == 0:
        #         result.append(output[:])
        #         return
        #     for i in range(len(nums)):
        #         val = nums.pop(i)
        #         output.append(val)
        #         if val not in seen:
        #             helper(nums,output)
        #         seen.add(val)
        #         output.pop()
        #         nums.insert(i,val)
        #     return result
        # return helper(nums,[])
        # # Time complexity - O(n*n!)


        # Might contain duplicates
        # Remove if num in path : continue. Don't skip it

        result = []
        def backtrack(path):
            # Base case
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in set(nums):
                if path.count(num) == nums.count(num):
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
