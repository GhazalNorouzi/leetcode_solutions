"""
Problem: Two Sum
Link: https://leetcode.com/problems/two-sum/
Category: Arrays
Author: Ghazal Norouzi

Description:
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

Approach:
1. Brute Force: check all pairs (O(n^2))
2. Optimized: Use HashMap to store numbers and indices (O(n))

Time Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums, target):
    num_map = {}
    for i, num in enumerate(nums):
        if target - num in num_map:
            return [num_map[target - num], i]
        num_map[num] = i
