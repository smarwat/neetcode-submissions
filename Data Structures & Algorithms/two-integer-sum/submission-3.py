class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair = {}
        for i, num in enumerate(nums):
           comp = target - num
           if num in pair:
                return [pair[num], i]
           pair[comp] = i