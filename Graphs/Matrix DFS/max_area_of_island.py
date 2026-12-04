# Max Area of Island (LeetCode 695) - Medium
#
# Approach (DFS, the active version): scan every cell; from each land cell
# run dfs, which returns 0 for out of bounds / water / already visited,
# otherwise marks the cell visited and returns 1 + the areas of its 4
# neighbours. Keep the max over all islands. A visited set is used instead
# of sinking, so the input grid is not modified.
#
# Time:  O(m * n) - each cell is visited once
# Space: O(m * n) - visited set + recursion depth (worst case all land)
#
# The BFS version is below the first return (unreachable as written; it is
# kept as a second approach). See Graphs/Matrix BFS/max_area_of_island.py.

from collections import deque
from typing import List


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        # Time complexity - O(m*n)
        # Space complexity - O(m*n)

        # Using DFS
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def dfs(r,c):
            if r < 0 or r == ROWS or c < 0 or c == COLS or grid[r][c] == 0 or (r,c) in visited:
                return 0 
            visited.add((r,c))
            # Return current cell + dfs response
            return 1 + (dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+ 1) + dfs(r,c- 1))
        
        # Main loop
        area = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = max(area,dfs(r,c))
        return area

        # Using BFS
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()
        # All 4 directions noted
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        
        def bfs(r,c):
            q.append((r,c))
            visited.add((r,c)) # Choose to sink or maintain viisted either is fine
            res = 1 
            while q:
                for i in range(len(q)):
                    row, col = q.popleft()
                    for dr, dc in directions:
                        nr, nc = row + dr, col + dc
                        if nr < 0 or nr == ROWS or nc < 0 or nc == COLS or grid[nr][nc] == 0 or (nr,nc) in visited:
                            continue
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        res += 1
            return res

        # Main loop to find a 1
        area = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = max(area, bfs(r,c))
        return area
