# Subsets II (LeetCode 90) - Medium
#
# Approach (active): backtracking template - save path, then for each
# choice skip it if it violates a constraint, else choose / go deeper / undo.
# Duplicates in nums ADD constraints:
#   1. for num in set(nums): try each value once per level, so the same
#      branch (e.g. starting with 2) isn't built twice.
#   2. num > path[-1] -> skip: keep paths non-increasing so each subset is
#      built in one order only. > (not >=) so equal values like [2,2] are allowed.
#   3. path.count(num) == nums.count(num) -> skip: can't use more copies of
#      a value than nums has.
# Time:  O(n^2 * 2^n) - up to 2^n subsets; .count() is O(n) per check
# Space: O(n) recursion depth / path (not counting the output)
#
# Approach (commented out): sort, then include/exclude decision tree with an
# index. After the "include nums[i]" branch, skip every copy of nums[i]
# before the "exclude" branch, so equal values aren't excluded separately.
# Time: O(n * 2^n), Space: O(n). Note: nums.sort() sorts in place and
# returns None, so use nums = sorted(nums) or just nums.sort().

from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # result = []
        # subsets = []
        # # nums = nums.sort() This apparently sorts in place and returns None
        # nums = sorted(nums)
        # def helper(i, nums, result, subsets):
        #     # Base case 
        #     if i >= len(nums):
        #         result.append(subsets.copy())
        #         return  # We go back to function on hold
        #     # Decision to inlude nums[i]
        #     subsets.append(nums[i])
        #     helper(i + 1, nums, result, subsets)
        #     subsets.pop() # Backtracking step

        #     # Decision not to include nums[i]
        #     while i + 1 < len(nums) and nums[i] == nums[i+1]:
        #         i += 1 # Keep incrementing until numbers are the same
        #     helper(i + 1, nums, result, subsets)
        
        # helper(0, nums, result, subsets)
        # return result

        # Contains duplicates so no constraints
        result = []
        def backtrack(path):
            result.append(path[:])

            # Choices
            for num in set(nums):
                # Has to have some base case though
                if path and num > path[-1]:
                    continue
                if path.count(num) == nums.count(num):
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        
        backtrack([])
        return result
