class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s = defaultdict(list)

        for i in strs:
            x = "".join(sorted(i))
            s[x].append(i)

        return list(s.values())
        
        