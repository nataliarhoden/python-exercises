# Given an array nums of size n, return the majority element.
# The majority element is the element that appears more than ⌊n / 2⌋ times. 
# You may assume that the majority element always exists in the array.

from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        res = 0
        count = 0

        for i in nums:

            if count == 0:
                res = i

            if i == res:
                count += 1
            else:
                count -= 1

        return res

x = Solution()
x.majorityElement(nums = [2,2,1,1,1,2,2])
        