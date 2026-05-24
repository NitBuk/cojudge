from typing import List


class TrieNode:
    __slots__ = ('children', 'word')

    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            node = root
            for ch in w:
                node = node.children.setdefault(ch, TrieNode())
            node.word = w

        rows, cols = len(board), len(board[0])
        out: List[str] = []

        def dfs(r: int, c: int, node: TrieNode):
            ch = board[r][c]
            nxt = node.children.get(ch)
            if nxt is None:
                return
            if nxt.word is not None:
                out.append(nxt.word)
                nxt.word = None  # avoid duplicates
            board[r][c] = '#'
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                    dfs(nr, nc, nxt)
            board[r][c] = ch
            if not nxt.children:
                node.children.pop(ch, None)

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        return out
