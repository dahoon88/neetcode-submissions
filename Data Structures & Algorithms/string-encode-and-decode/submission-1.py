class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        for i in range(len(s)) : 
            j = i
            while j < len(s):
                if s[j] == "#" : 
                    lenght = int(s[i])
                    res.append(s[j + 1: j + 1 + lenght])
                    break
                j += 1
            i = j + 1 + lenght
        
        return res
        