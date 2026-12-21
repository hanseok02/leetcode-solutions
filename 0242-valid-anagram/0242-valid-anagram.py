class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): # if the lengths don't match, it means they're automatically not an anagram
            return False
        else:
            count_s, count_t = {}, {} # keeps count of all the letters

            for i in range(len(s)):
                count_s[s[i]] = 1 + count_s.get(s[i], 0) # for every character, we want to increment the count. Get allows for a default(0) in case where the key isn't in the hashmap yet
                count_t[t[i]] = 1 + count_t.get(t[i], 0)
            
            return count_s == count_t # this is a boolean check so we don't need to write if/else
