class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i in range(len(nums)):
            seen[nums[i]]=i
        for i in range(len(nums)):
            compliment=target-nums[i]
            if compliment in seen and seen[compliment] !=i:
                return [i,seen[compliment]] 
        