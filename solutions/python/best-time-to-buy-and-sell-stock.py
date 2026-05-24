from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        lo = float('inf')
        for p in prices:
            if p < lo:
                lo = p
            elif p - lo > best:
                best = p - lo
        return best
