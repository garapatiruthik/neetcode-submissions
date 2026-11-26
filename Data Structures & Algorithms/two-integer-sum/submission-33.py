class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        t = {}
        for x,i in enumerate(nums):
            dif = target - i
            if dif in t:
                return [min(x,t[dif]),max(x,t[dif])]
            t[i] = x
        