from typing import List


class Solution:
    def numIslands(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        seen = [[False] * cols for _ in range(rows)]
        count = 0

        def dfs(r: int, c: int):
            stack = [(r, c)]
            while stack:
                x, y = stack.pop()
                if x < 0 or x >= rows or y < 0 or y >= cols:
                    continue
                if seen[x][y] or not grid[x][y]:
                    continue
                seen[x][y] = True
                stack.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] and not seen[r][c]:
                    count += 1
                    dfs(r, c)
        return count
