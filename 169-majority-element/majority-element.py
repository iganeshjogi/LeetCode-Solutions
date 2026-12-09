class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        frequency = {}

        for i in nums:
            if i in frequency:
                frequency[i] += 1
            else:
                frequency[i] = 1

        for i in frequency:
            if frequency[i] > len(nums) // 2:
                return i