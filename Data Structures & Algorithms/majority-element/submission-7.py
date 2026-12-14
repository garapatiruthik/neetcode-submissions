class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        

        d = {}
        n = len(nums)//2
        for i in nums:
            d[i] = 1+d.get(i,0)
        for i in d:
            if d[i] > n:
                return i
        