from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        rows, cols = len(heights), len(heights[0])
        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]

        def dfs(r: int, c: int, seen: List[List[bool]]):
            stack = [(r, c)]
            while stack:
                x, y = stack.pop()
                if seen[x][y]:
                    continue
                seen[x][y] = True
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rows and 0 <= ny < cols \
                            and not seen[nx][ny] and heights[nx][ny] >= heights[x][y]:
                        stack.append((nx, ny))

        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols - 1, atlantic)
        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows - 1, c, atlantic)

        return [[r, c] for r in range(rows) for c in range(cols)
                if pacific[r][c] and atlantic[r][c]]
