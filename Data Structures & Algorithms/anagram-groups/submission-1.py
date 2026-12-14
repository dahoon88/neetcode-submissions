class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # using hash map as key : count the number of how mnay 26 alphabet is the word using and the value is the sublist
        
        res = defaultdict(list)
        for s in strs :
            count = [0] * 26
            for c in s : 
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        
        return list(res.values())