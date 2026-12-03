# Shortest Path in Binary Matrix (LeetCode 1091) - Graphs, Matrix BFS
# Approach: BFS from (0, 0), one level per step, so the first time we reach
#           (n-1, n-1) the path is shortest. Moves go in all 8 directions
#           (diagonals included). Mark cells visited when they're queued.
#           Fixes from my first version:
#             - add the 4 diagonal directions (the problem allows them)
#             - return -1 right away if the start cell is blocked
#             - length counts CELLS, so it starts at 1 (a 1x1 grid of 0 -> 1)
#             - return -1 when the end is never reached (not `length`)
# Time: O(n^2)  |  Space: O(n^2)

from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] == 1:                 # FIX: start is blocked
            return -1
        q = deque()
        visited = set()
        q.append((0,0)) # Becasue we have been told it starts from 0,0
        visited.add((0,0))
        length = 1 # Length to the shortest path   (FIX: counts cells, so start at 1)
        directions = [[0,1],[0,-1],[1,0],[-1,0],
                      [1,1],[1,-1],[-1,1],[-1,-1]]   # FIX: diagonals are allowed
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length # Happy path last cell
                # If not then 
                for dr,dc in directions:
                    if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or (r+dr,c+dc) in visited or grid[r+dr][c+dc] == 1:
                        continue
                    q.append((r+dr,c+dc))
                    visited.add((r+dr,c+dc))
            length += 1
        return -1                           # FIX: end was never reached
        # Time complexity - O(n^2)
        # Space complexity - O(n^2)
