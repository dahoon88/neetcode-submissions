class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_hash = {}
        for i, n in enumerate(nums):
            if n in my_hash:
                return True
            my_hash.append(n)
        
        return False