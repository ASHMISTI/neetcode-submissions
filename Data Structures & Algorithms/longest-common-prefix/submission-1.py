class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==1:
            return strs[0]
        else:
            s=''
            flag=''
            for i in range(0,len(min(strs,key=len))):
                for j in range(1,len(strs)):
                    if strs[0][i]==strs[j][i]:
                        flag=strs[0][i]
                    else:
                        flag=''
                        return s
                s+=flag
            return s

           

        