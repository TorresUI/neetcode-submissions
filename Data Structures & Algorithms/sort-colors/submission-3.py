class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l, r = 0, len(nums) - 1
        i = 0
        while i <= r:
            if nums[i] == 0:
                print("???")
                #swap i and l
                tmp = nums[l]
                nums[l] = 0
                nums[i] = tmp

                #increment l
                l += 1
                
            elif nums[i] == 2:
                print("???")
                tmp = nums[r]
                nums[r] = 2
                nums[i] = tmp
                r -= 1
                continue
            i += 1
    
