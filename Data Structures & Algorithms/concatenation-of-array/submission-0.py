class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = [] # init a empty list
        for i in range(2*len(nums)):
            res.append(nums[i % len(nums)])

        
        
        return res;
        