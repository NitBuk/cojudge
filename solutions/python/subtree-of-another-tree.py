class Solution:
    def isSubtree(self, root, subRoot) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False

        def same(a, b):
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

        if same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
