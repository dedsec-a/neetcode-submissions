from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        suffix = 1
        res = [1] * len(nums)  # Pre-allocate list size
        
        for i in range(len(nums)):
            res[i] = prefix # we do this becuase we start the list as empty list
            prefix *= nums[i]
            
        for j in range(len(nums) - 1, -1, -1):  # Start at len(nums)-1, stop before -1
            res[j] *= suffix # here we are combining the list
            suffix *= nums[j]
            
        return res
