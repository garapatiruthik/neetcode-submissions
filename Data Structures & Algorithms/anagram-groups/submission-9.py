class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s = {}

        for i in strs:
            x = "".join(sorted(i))
            if x not in s:
                s[x] = [i]
            else:
                s[x].append(i)

        return list(s.values())
        
        