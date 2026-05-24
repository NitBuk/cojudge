from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
        need = Counter(t)
        missing = len(t)
        l = 0
        best_l, best_r = 0, -1
        for r, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[l]] < 0:
                    need[s[l]] += 1
                    l += 1
                if best_r == -1 or r - l < best_r - best_l:
                    best_l, best_r = l, r
                need[s[l]] += 1
                missing += 1
                l += 1
        return s[best_l:best_r + 1] if best_r != -1 else ""
