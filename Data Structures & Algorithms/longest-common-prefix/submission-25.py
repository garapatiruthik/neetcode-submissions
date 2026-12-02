class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        x = min(strs)
        for i in strs:
            l = len(x)
            if l==0 or x[0] != i[0]:
                return ""
            while l>=0:
                if x[:l]!=i[:l]:
                    pass
                else:
                    x=x[:l]
                    break
                l -= 1


        return x
            


        