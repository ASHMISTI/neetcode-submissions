class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen={}
        for i in strs:
            x=''.join(sorted(i))
            if x in seen:
                seen[x].append(i)
            else:
                seen[x]=[i]
        return list(seen.values())