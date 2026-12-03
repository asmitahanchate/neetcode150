# Flood Fill (LeetCode 733) - Graphs, Matrix BFS  (second attempt, Dec 3)
# TODO: COME BACK TO THIS PROBLEM.
#
# Same BFS as flood_fill.py. Mistakes in this attempt before it worked:
#   - early return compared with origin_color (always true) instead of color
#   - ROWS and COLS were never defined
#   - the bounds check was backwards: it skipped neighbours INSIDE the grid
#   - recolor + append were outside the `for dr, dc` loop
# The `for i in range(len(q))` level loop isn't needed here (no step count).
# Time: O(m * n)  |  Space: O(m * n)

from collections import deque

class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        # Use BFS
        # For comparison
        ROWS, COLS = len(image), len(image[0])
        origin_color = image[sr][sc]
        q = deque()
        # Don't need visited since we are modifying the image itself
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        if image[sr][sc] == color:
            return image # Early return as stated
        q.append((sr,sc))
        image[sr][sc] = color #Marked visited
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                for dr, dc in directions:
                    nr,nc = r+dr, c+dc
                    if nr < 0 or nc < 0 or nr == ROWS or nc == COLS or image[nr][nc] != origin_color:
                        continue
                    image[nr][nc] = color
                    q.append((nr,nc))
        return image
