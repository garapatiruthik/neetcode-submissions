class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num = sorted(nums)
        cn,mx = 0,0
        if len(nums) == 0:
            return 0
        for i in range(1,len(num)):
            if num[i] == num[i-1]+1:
                cn += 1
            elif num[i] == num[i-1]:
                pass
            else:
                if cn >= mx:
                    mx = cn
                cn = 0

            if cn>= mx:
                mx = cn
        
        return mx+1
