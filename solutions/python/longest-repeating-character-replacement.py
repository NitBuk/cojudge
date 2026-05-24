from collections import Counter


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = Counter()
        best = 0
        max_freq = 0
        l = 0
        for r, ch in enumerate(s):
            counts[ch] += 1
            max_freq = max(max_freq, counts[ch])
            if (r - l + 1) - max_freq > k:
                counts[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best
