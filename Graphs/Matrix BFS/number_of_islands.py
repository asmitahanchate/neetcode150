# Number of Islands (LeetCode 200) - Graphs, Matrix BFS / DFS
# Approach: Scan every cell. Each "1" that hasn't been visited starts a new
#           island: count it, then BFS (or DFS) from it to mark every connected
#           land cell (4 directions) so it isn't counted again.
#           BFS version (active): a visited set; bounds checked before grid.
#           DFS version (commented out): "sink" each land cell by setting it to
#           "0", which replaces the visited set but modifies the grid.
# Time: O(m * n)  |  Space: O(m * n) for visited (BFS queue up to O(min(m, n)))

from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # ROWS ,COLS = len(grid), len(grid[0])
        # numsIslands = 0

        # # Actual DFS 
        # def dfs (r,c):
        #     # Down, up, right, left
        #     directions = [[1,0],[-1,0],[0,1],[0,-1]]
        #     # Base case 
        #     if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == "0":
        #         return 
        #     grid[r][c] = "0" # Sink the island
        #     for dr, dc in directions:
        #         dfs(r+dr, c+dc)

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == "1":
        #             dfs (r,c)
        #             numsIslands += 1
        # return numsIslands

        # Using BFS
        rows, cols = len(grid), len(grid[0])
        visited = set()
        numIslands = 0
        directions = [[0,1],[1,0],[0,-1],[-1,0]]

        def bfs(r,c):
            q = deque()
            visited.add((r,c))
            q.append((r,c))
            while q:
                for i in range(len(q)):
                    r,c = q.popleft()
                    for dr, dc in directions:
                        nr = r + dr 
                        nc = c + dc
                        if nr < 0 or nc < 0 or nr == rows or nc == cols or grid[nr][nc] == "0" or (nr,nc) in visited:
                            continue
                        q.append((nr,nc))
                        visited.add((nr,nc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    numIslands += 1
        return numIslands
