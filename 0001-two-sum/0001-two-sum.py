class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        prevMap = {} # val : index --> here, val is the key, and index is the value we're looking up.

        for i, n in enumerate(nums): # i = index, n = value
            diff = target - n # we check for the difference first before adding to the hashmap
            if diff in prevMap: # if the difference is in the hashmap, then we print the indexes that makes the two sum.
                return [prevMap[diff], i]
            else:
                prevMap[n] = i # if the difference is not in the hashmap, add the key(value) and its index(hash value)
        return

        