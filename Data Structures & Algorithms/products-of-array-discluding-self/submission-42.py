class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        numr = [1]*len(nums)
        numl = [1]*len(nums)
        x = 1
        numr[0] = nums[0]
        numl[-1] = nums[-1]
        for i in nums[1:]:
            numr[x] = numr[x-1]*i
            x += 1

        x = len(nums)-2

        for i in reversed(nums[:-1]):
            numl[x] = numl[x+1]*i
            x -= 1

        num = [1]*len(nums)

        for i in range(0,len(nums)):
            if i == 0 or i == len(nums)-1:
                if i == 0:
                    num[i] = numl[i+1]
                else:
                    num[i] = numr[i-1]

            else:
                num[i] = numr[i-1]*numl[i+1]

        return num
        