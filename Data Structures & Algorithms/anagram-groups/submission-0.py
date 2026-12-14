class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # we need to scan the list and compare if it is a anagram with 
        # others. and if the other string is a anagram with what we 
        # compared, we need to make a sublist and remove from a 
        # original 
        # list (strs)
        rs = []
        seen = []
        for i in range(len(strs)):
            if i in seen : 
                continue
            sublist = [strs[i]]
            j = i + 1
            while j < len(strs):
                if j in seen :
                    j += 1
                    continue
                if self.checkanagram(strs[i], strs[j]):
                    seen.append(j)
                    sublist.append(strs[j])
                j += 1
            rs.append(sublist)
        
        return rs


    def checkanagram(self, s : str, t: str) -> bool : 
        if len(s) != len(t) : 
            return False
        hashS = {}
        hashT = {}
        for i in range(len(s)):
            hashS[s[i]] = 1 + hashS.get(s[i], 0)
            hashT[t[i]] = 1 + hashT.get(t[i], 0)
        
        for char in hashS : 
            if hashS[char] != hashT.get(char, 0):
                return False
        return True

