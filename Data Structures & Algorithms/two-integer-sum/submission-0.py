class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #  we need to return the indices --> we can use a Map sort of
        my_map = {} # the intial empty map it will store the no and the index
        for i  in range(len(nums)):
            complement = target-nums[i] # this is the value that we are looking for
            if complement in my_map:
                # we are going to return the indices
                return [my_map[complement] , i]
            my_map[nums[i]] = i# we add the value and the index
        
        return []