class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair = {}
        for i, num in enumerate(nums):
           pair[target - num] = i
        for i, num in enumerate(nums):
            if num in pair and pair[num] != i:
                return [i, pair[num]]