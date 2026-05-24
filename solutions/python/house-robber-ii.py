from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def line(arr):
            prev = curr = 0
            for n in arr:
                prev, curr = curr, max(curr, prev + n)
            return curr

        return max(line(nums[1:]), line(nums[:-1]))
