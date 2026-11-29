class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numCheck = set()
        for num in nums:
            if num in numCheck:
                return True
            else:
                numCheck.add(num)
        return False