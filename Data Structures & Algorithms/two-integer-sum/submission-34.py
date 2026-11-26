class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        t = {}
        for x,i in enumerate(nums):
            dif = target - i
            if dif in t:
                return [t[dif],x]
            t[i] = x
        