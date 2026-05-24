from typing import List


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]):
        idx = {v: i for i, v in enumerate(inorder)}
        self.pre_i = 0

        def build(lo: int, hi: int):
            if lo > hi:
                return None
            val = preorder[self.pre_i]
            self.pre_i += 1
            node = TreeNode(val)  # noqa: F821 (injected by runner)
            m = idx[val]
            node.left = build(lo, m - 1)
            node.right = build(m + 1, hi)
            return node

        return build(0, len(inorder) - 1)
