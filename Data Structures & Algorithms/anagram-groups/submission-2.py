class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #sorting algo
        res={}
        for s in strs:
            key=''.join(sorted(s))
            if key not in res:
                res[key]=[s]
            else:
                res[key].append(s)
        return list(res.values())