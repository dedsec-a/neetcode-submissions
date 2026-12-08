class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort() # we sort the given array
        left = 0;
        right = 1;
        while right<len(nums):
            if(nums[left] == nums[right]):

                return True
            left+=1;
            right+=1;
        
        return False;
        
