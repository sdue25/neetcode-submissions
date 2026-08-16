class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        inList = []
        for i in nums:
            if i in inList:
                return True
            inList.append(i)
        return False