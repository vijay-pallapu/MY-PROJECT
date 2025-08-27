class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d1={}
        for i in range(len(nums)):
            dif=target-nums[i]
            if dif in d1:
                return [i,d1[dif]]

            else:
                d1[nums[i]]=i    
        
        