class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        res = defaultdict(list) # mapping charCount to the list of Anagrams key : index

        for s in strs: # for all string s in strs
            count = [0] * 26 # a ... z
            for c in s: # for all character c in string s
                count[ord(c) - ord("a")] += 1
            
            res[tuple(count)].append(s) # lists cannot be keys so we do tuples cuz tuples are non-mutable
        
        return list(res.values())
