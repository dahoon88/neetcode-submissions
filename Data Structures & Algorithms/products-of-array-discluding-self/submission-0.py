class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_counter = 0
        all_product = 1
        for num in nums :
            if num == 0 :
                zero_counter += 1
            else :
                all_product *= num
        
        if zero_counter == 1 : 
            for i in range(len(nums)):
                if nums[i] != 0 : 
                    nums[i] = 0
                else : 
                    nums[i] = all_product
        
        elif zero_counter > 1:
            return [0] * len(nums)
            
        
        else : 
            for i in range(len(nums)):
                nums[i] = all_product // nums[i]
        

        return nums
        
        