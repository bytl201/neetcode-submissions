class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        new_nums = [0] * 3

        for i in nums:
            new_nums[i] += 1
        
        last = 0
        for i in range(len(new_nums)):

            for j in range(last, last+new_nums[i]):
                nums[j] = i
            last += new_nums[i]
        
        