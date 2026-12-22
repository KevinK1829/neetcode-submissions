class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        diffMap = {}

        for idx, currNum in enumerate(nums):
            diff = target - currNum
            if diff in diffMap:
                return [diffMap[diff], idx]
            diffMap[currNum] = idx

        