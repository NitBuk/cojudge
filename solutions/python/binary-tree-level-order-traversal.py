from collections import deque
from typing import List


class Solution:
    def levelOrder(self, root) -> List[List[int]]:
        if root is None:
            return []
        out = []
        q = deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            out.append(level)
        return out
