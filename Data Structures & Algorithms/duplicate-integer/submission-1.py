class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)
        #1 Sort: O(n log n)
        # nums.sort()
        # for i in range(1, len(nums)):
        #     if num[i] == nums[i-1]:
        #         return True
        # return False

        # Harsh: O(n)
        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         return True
        #         seen.add(num)
        # return False

        # Harsh 2
        return len(set(nums)) != len(nums)