class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sort and compare (i know that using hashset make it complete by O(n) but i don't know how to use it.)
        nums = sorted(nums)
        res = 0
        max_res = 0
        for i in range(len(nums) - 1):
            if nums[i] + 1 == nums[i + 1] : 
                res += 1
                if res > max_res:
                    max_res = res
            else : 
                res = 0
        
        return max_res