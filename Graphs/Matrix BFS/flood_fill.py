# Flood Fill (LeetCode 733) - Graphs, Matrix BFS
# Approach: BFS from (sr, sc). Recolor each cell when it's queued, so the new
#           color itself marks it as visited (no visited set needed). Only
#           spread to 4-directional neighbours that still have the ORIGINAL
#           color. Bounds are checked before reading image[...].
#           Early return: if the start already has the new color, return the
#           image unchanged. Without it, recolored cells would still match
#           orig_color and the BFS would never stop.
# Time: O(m * n)  |  Space: O(m * n) for the queue in the worst case

from collections import deque

class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        # Use BFS and instead of visited just change the color 
        q = deque()
        ROWS, COLS = len(image), len(image[0])
        if image[sr][sc] == color:
            return image #Not sure what to return when it says return early
        orig_color = image[sr][sc]
        q.append((sr,sc))
        image[sr][sc] = color #Instead of visited keep this count

        directions = [[0,1],[0,-1],[-1,0],[1,0]]
        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or image[r+dr][c+dc] != orig_color:
                    continue
                image[r+dr][c+dc] = color
                q.append((r+dr,c+dc))
        return image
