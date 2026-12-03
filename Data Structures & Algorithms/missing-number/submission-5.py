class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        tmpSet = set(nums)

        for i in range(len(nums) + 1):
            if i not in tmpSet:
                return i