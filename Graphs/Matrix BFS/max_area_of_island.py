# Max Area of Island (LeetCode 695) - Medium
#
# Approach (BFS, the second version in this file): scan every cell; for
# each unvisited land cell, BFS from it with a queue + visited set and count
# res += 1 for every new land neighbour queued (res starts at 1 for the
# start cell). Keep the max over all islands. Neighbours come from the
# popped (row, col), not the start (r, c).
#
# Time:  O(m * n) - each cell is queued at most once
# Space: O(m * n) - visited set + queue
#
# Note: the DFS version comes first in this file, so its return runs and the
# BFS code below it is unreachable. To run BFS, comment out the DFS section.
# See Graphs/Matrix DFS/max_area_of_island.py for the DFS write-up.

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
