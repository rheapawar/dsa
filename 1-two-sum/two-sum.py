class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in map:
                return [i, map[complement]]
            else:
                map[n] = i
        