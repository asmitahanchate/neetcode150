# Shortest Path in Binary Matrix (LeetCode 1091) - Graphs, Matrix BFS
# Approach: BFS from (0, 0), one level per step, so the first time we reach
#           (n-1, n-1) the path is shortest. Moves go in all 8 directions
#           (diagonals included). Mark cells visited when they're queued.
#           - return -1 right away if the start or end cell is blocked
#           - length counts CELLS, so it starts at 1
#           - return -1 if the end is never reached
#           - check bounds BEFORE reading grid[r+dr][c+dc]: `or` stops at the
#             first True, so bounds first avoids IndexError
# Time: O(n^2)  |  Space: O(n^2)

from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()
        # Base case if source or origin is 1 then return -1
        if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
            return -1 
        q.append((0,0))
        visited.add((0,0))
        length = 1
        # 8 directions
        directions = [[1,0],[0,1],[-1,0],[0,-1],[1,-1],[-1,1],[1,1],[-1,-1]]


        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                if r == ROWS - 1 and c == COLS -1:
                    return length
                for dr,dc in directions:
                    if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or grid[r+dr][c+dc] == 1 or (r+dr,c+dc) in visited:
                        continue
                    q.append((r+dr,c+dc))
                    visited.add((r+dr,c+dc))
            length += 1
        return -1 
