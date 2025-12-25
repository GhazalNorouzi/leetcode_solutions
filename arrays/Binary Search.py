"""
Problem: Binary Search
Link: https://leetcode.com/problems/binary-search/
Category: Arrays / Searching
Author: Ghazal Norouzi

Description:
Given a sorted array of integers nums and an integer target, return the index of target
if it exists in nums. Otherwise, return -1.

Approach:
1. Initialize left and right pointers at the start and end of the array.
2. Repeatedly check the middle element:
   - If equal to target → return its index.
   - If target < mid → move right pointer left.
   - If target > mid → move left pointer right.
3. Continue until pointers cross.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
