class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) -1 
        res = float("inf")
        while l<= r:
            middle = (l+r)//2
            if nums[middle] > nums[r]:
                res = min(res,nums[r])
                l = middle + 1  
            else:
                res = min(res,nums[middle])
                r = middle - 1
        return res
            

