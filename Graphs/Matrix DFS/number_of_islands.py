# Number of Islands (LeetCode 200) - Medium
#
# Approach: DFS "sink the island". Scan every cell; when you hit a "1",
# that's a new island, so count it and run DFS from it. The DFS turns each
# land cell it reaches into "0" (sinks it), then recurses in 4 directions,
# so the same island is never counted twice. No visited set needed because
# the grid itself records what's been seen (note: this modifies the input).
# Base case checks bounds first, then whether the cell is water/already sunk.
#
# Time:  O(m * n) - each cell is sunk at most once
# Space: O(m * n) - recursion depth in the worst case (grid all land)
#
# (BFS version with a visited set is in Graphs/Matrix BFS/number_of_islands.py)

from collections import deque
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS ,COLS = len(grid), len(grid[0])
        numsIslands = 0
        directions = [[0,1],[1,0],[-1,0],[0,-1]]

        # DFS
        def dfs (r,c, grid):
            if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] == "0":
                return
            grid[r][c] = "0" # Mark something else or sink the island
            for dr, dc in directions:
                dfs(r+dr,c+dc,grid)

        count = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r,c,grid)
                    count += 1
        return count

        # # Using BFS
        # rows, cols = len(grid), len(grid[0])
        # visited = set()
        # numIslands = 0
        # directions = [[0,1],[1,0],[0,-1],[-1,0]]

        # def bfs(r,c):
        #     q = deque()
        #     visited.add((r,c))
        #     q.append((r,c))
        #     while q:
        #         for i in range(len(q)):
        #             r,c = q.popleft()
        #             for dr, dc in directions:
        #                 nr = r + dr
        #                 nc = c + dc
        #                 if nr < 0 or nc < 0 or nr == rows or nc == cols or grid[nr][nc] == "0" or (nr,nc) in visited:
        #                     continue
        #                 q.append((nr,nc))
        #                 visited.add((nr,nc))

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == "1" and (r,c) not in visited:
        #             bfs(r,c)
        #             numIslands += 1
        # return numIslands
