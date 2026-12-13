# Subsets (LeetCode 78) - Medium
#
# Approach: backtracking with the template
#   save path -> for each choice: skip if it violates constraints ->
#   make a choice -> go deeper -> undo.
# Every path is a valid subset, so it is saved as soon as we reach it
# (no "full length" base case). Constraint: only add a number that is
# bigger than the last one in the path. That one check blocks both bad
# cases: reusing a number ([1,1]) and the same subset in a different
# order ([2,1] after [1,2]). Each subset gets built once, in increasing
# order. Works without sorting nums because the loop checks every number
# each time; it relies on nums being distinct (guaranteed here).
#
# Time:  O(n * 2^n) - 2^n subsets, copying each takes up to n
# Space: O(n) recursion depth / path (not counting the output)

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:


        result = []
        def backtrack(path):
            result.append(path[:])
            
            for num in nums:
                # If vilotaes constraints
                if path and num <= path[-1]: #Basically to not add smaller numbers
                    continue
                # Make a choice 
                path.append(num)
                # Go deeper
                backtrack(path)
                # Undo
                path.pop()
        backtrack([])
        return result
