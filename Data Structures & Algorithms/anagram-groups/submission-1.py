class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash1 = dict()

        for st in strs:
            key = "".join(sorted(st))
            if key in hash1:
                hash1[key].append(st)
            else:
                hash1[key] = [st]
        
        return list(hash1.values())