class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        d = 0
        c = []
        n = len(nums)
        for i in range(0,n):
            if nums[i]==val:
                d += 1
                c.append(i)

        diff = 0
        for x in c:
            x -= diff
            nums.pop(x)
            diff += 1
            

        return n-d
        