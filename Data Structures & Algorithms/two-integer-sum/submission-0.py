class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # key difference
        # value position for number to create difference

        diffMap = {}

        for i in range(len(nums)):
            if nums[i] in diffMap: return [diffMap[nums[i]], i]
            diffMap[target - nums[i]] = i
        
        print(diffMap)
        return [0,0]
        