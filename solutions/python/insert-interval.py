from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i, interval in enumerate(intervals):
            # newInterval ends before this one starts — insert and append the rest.
            if newInterval[1] < interval[0]:
                res.append(newInterval)
                return res + intervals[i:]
            # newInterval starts after this one ends — keep this one, keep going.
            if newInterval[0] > interval[1]:
                res.append(interval)
            # Overlap — merge.
            else:
                newInterval = [
                    min(newInterval[0], interval[0]),
                    max(newInterval[1], interval[1]),
                ]
        res.append(newInterval)
        return res
