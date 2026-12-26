class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        table = dict()

        for i in range(len(nums)):
            num = nums[i]

            if target - num in table:
                return [table[target-num], i]

            table[num] = i