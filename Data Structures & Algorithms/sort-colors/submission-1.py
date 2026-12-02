class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        tempMap = defaultdict(int)

        for n in nums:
            tempMap[n] += 1
        
        redArray = [0] * tempMap[0]
        whiteArray = [1] * tempMap[1]
        blueArray = [2] * tempMap[2]
        res = redArray + whiteArray + blueArray
        for i in range(len(nums)):
            nums[i] = res[i]