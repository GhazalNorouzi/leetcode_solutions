"""
Problem: Contains Duplicate
Link: https://leetcode.com/problems/contains-duplicate/
Category: Arrays / HashSet
Author: Ghazal Norouzi

Description:
Given an integer array nums, return True if any value appears at least twice
in the array, and False if every element is distinct.

Approach:
1. Use a set to store seen numbers.
2. Iterate over the array:
   - If number already in set → duplicate found.
   - Otherwise add number to set.

Time Complexity: O(n)
Space Complexity: O(n)
"""


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True

            seen.add(i)
        return False