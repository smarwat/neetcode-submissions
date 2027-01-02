class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        a = set(nums)
        res = 0
        seen = set()
        for num in a:
            curr = 1
            if num - 1 not in a:
                while num + 1 in a:
                    curr += 1
                    num += 1
            res = max(res, curr)
        return res
            
            