# Time complexity: O(n)

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        duplicate_element = set()
        for num in nums:
            if num in duplicate_element:
                return True
            duplicate_element.add(num)
        return False
