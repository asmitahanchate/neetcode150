# Combination Sum (LeetCode 39) - Medium
#
# Approach (active): backtracking template.
#   Answer: sum(path) == target -> save and return (more positive numbers
#           can only overshoot).
#   Hopeless: sum(path) > target -> return. This one is required: reuse is
#           allowed, so without it [2,2,2,...] grows forever (RecursionError).
#   Bad choice: num < path[-1] -> continue. Keeps paths non-decreasing so
#           [2,2,3] is built once (not [2,3,2] / [3,2,2]); < not <= because
#           the same number may be reused.
#
# Time:  O(n^(t/m + 1)) roughly - t = target, m = smallest candidate; the
#        tree is at most t/m deep with up to n branches per level
# Space: O(t/m) path / recursion depth (not counting the output)
#
# Approach (commented out): include/exclude with index i. Include: call
# dfs(i) again (same number can be reused); exclude: dfs(i + 1).

from typing import List


class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # result = []
        # combinations = []
        # # Here we don't care about k so no base case

        # def dfs(i, nums, result, combinations, target):
        #     # Base case. index goes out of bounds
        #     if sum(combinations) == target:
        #         result.append(combinations.copy())
        #         return 
        #     if i >= len(nums) or sum(combinations)> target:
        #         return # pop back up we don't need this
        #     # To include 
        #     combinations.append(nums[i])
        #     # We can call it on the same number as many times so not i+1
        #     dfs(i, nums, result, combinations, target)
        #     # To not include
        #     combinations.pop()
        #     dfs(i+1, nums, result, combinations, target)
        # dfs(0, nums, result, combinations, target)
        # return result


        result = []
        nums.sort() #For safety
        def backtrack(path):
            # Has contraints 
            # Base case
            if sum(path) == target:
                result.append(path[:])
                return
            if sum(path) > target:
                return
            for num in nums:
                # Duplicates are allowed 
                if path and num < path[-1]:
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
