class Solution:
    def maxPathSum(self, root) -> int:
        self.best = float('-inf')

        def gain(node):
            if node is None:
                return 0
            l = max(gain(node.left), 0)
            r = max(gain(node.right), 0)
            self.best = max(self.best, node.val + l + r)
            return node.val + max(l, r)

        gain(root)
        return int(self.best)
