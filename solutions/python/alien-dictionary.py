from collections import defaultdict, deque
from typing import List


class Solution:
    def alienOrder(self, words: List[str]) -> str:
        adj = defaultdict(set)
        indeg = {c: 0 for w in words for c in w}
        for a, b in zip(words, words[1:]):
            for ca, cb in zip(a, b):
                if ca != cb:
                    if cb not in adj[ca]:
                        adj[ca].add(cb)
                        indeg[cb] += 1
                    break
            else:
                if len(a) > len(b):
                    return ""
        q = deque([c for c, d in indeg.items() if d == 0])
        out = []
        while q:
            c = q.popleft()
            out.append(c)
            for nxt in adj[c]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
        if len(out) != len(indeg):
            return ""
        return "".join(out)
