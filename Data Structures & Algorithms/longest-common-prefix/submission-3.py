class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest=min(strs,key=len)
        for i in range(len(shortest)):
            for j in range(1,len(strs)):
                if strs[0][i]!=strs[j][i]:
                    return strs[0][:i]
        return shortest
        
           

        