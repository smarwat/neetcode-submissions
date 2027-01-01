class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)
        result = []
        for val in range(len(buckets) - 1, 0, -1):
            for num in buckets[val]:
                result.append(num)
                if len(result) == k:
                    return result

        
            