from collections import deque
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #rotated = deque(nums)
        #rotated.rotate(k)
        #nums[:] = rotated #write back into same list as before

        k %= len(nums)
        nums[:] = nums[-k:] + nums[:-k]