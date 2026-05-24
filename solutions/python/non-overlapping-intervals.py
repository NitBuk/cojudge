from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x: x[1])
        prev_end = intervals[0][1]
        removed = 0
        for s, e in intervals[1:]:
            if s < prev_end:
                removed += 1
            else:
                prev_end = e
        return removed
