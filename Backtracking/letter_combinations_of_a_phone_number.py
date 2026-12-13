# Letter Combinations of a Phone Number (LeetCode 17) - Medium
#
# Approach: backtracking template where the CHOICES change at each level.
# len(path) tells us which digit we're on (path length works as the index),
# so at each level we only try the letters of digits[len(path)]. Picking
# from that digit's letters is already the rule, so no constraint check is
# needed (order matters here; the Subsets "<= path[-1]" check would wrongly
# block answers like "da" for "32"). Save "".join(path) when every digit has
# a letter, then return. Empty digits -> [].
#
# Time:  O(n * 4^n) - up to 4 letters per digit, joining each answer is O(n)
# Space: O(n) path / recursion depth (not counting the output)

from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digiToAlpha = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8":"tuv", "9": "wxyz"}
        # 0 and 1 not included
        # Combinations problem. Return ALL possible letter combinations that digits
        # can represent

        result = []
        if not digits:
            return []
        def backtrack(path):
            # Anything about duplicates? No
            #Base case 
            if len(path) == len(digits):
                result.append("".join(path))
                return

            for dig in digiToAlpha[digits[len(path)]]:
                # Make a choice
                
                path.append(dig)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
