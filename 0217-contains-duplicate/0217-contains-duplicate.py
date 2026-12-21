class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        hashset = set() # create a new hashset

        for n in nums:
            if n in hashset:
                return True
            else:
                hashset.add(n)
        return False
