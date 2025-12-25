"""
Problem: Product of Array Except Self
Link: https://leetcode.com/problems/product-of-array-except-self/
Category: Arrays
Author: Ghazal Norouzi

Description:
Given an integer array nums, return an array answer such that
answer[i] is equal to the product of all the elements of nums except nums[i].
You must write an algorithm that runs in O(n) time and without using division.

Approach:
1. Create two passes over the array.
2. First pass (left → right): store the product of all elements before each index.
3. Second pass (right → left): multiply by the product of all elements after each index.
4. No division is used.

Time Complexity: O(n)
Space Complexity: O(1)  (excluding the output array)
"""

def productExceptSelf(nums):
    n = len(nums)
    res = [1] * n
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]
    return res
