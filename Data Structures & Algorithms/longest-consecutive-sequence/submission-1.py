class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        a = set(nums)
        res = 0
        seen = set()
        for num in a:
            if num in seen:
                continue
            curr = 1
            temp = num
            while (temp + 1) in a:
                seen.add(temp)
                temp += 1
                curr += 1
            temp = num
            while (temp - 1) in a:
                seen.add(temp)
                temp -= 1
                curr += 1 
            res = max(res, curr)
        return res
            
            