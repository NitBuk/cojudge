from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                s = nums[i] + nums[l] + nums[r]
                if s == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    lv, rv = nums[l], nums[r]
                    while l < r and nums[l] == lv:
                        l += 1
                    while l < r and nums[r] == rv:
                        r -= 1
                elif s < 0:
                    l += 1
                else:
                    r -= 1
        return res
