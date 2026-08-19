class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freqMap = {}

        count = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1
        
        for n, c in freqMap.items():
            count[c].append(n)

        for arr in reversed(count):
            for j in arr:
                res.append(j)
                if len(res) == k: return res

        return res
