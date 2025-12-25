"""
Problem: Valid Anagram
Link: https://leetcode.com/problems/valid-anagram/
Category: Strings / HashMap
Author: Ghazal Norouzi

Description:
Given two strings s and t, return True if t is an anagram of s,
and False otherwise. An anagram is a word formed by rearranging letters of another.

Approach:
1. If lengths differ → not anagrams.
2. Count character frequencies using dictionaries.
3. Compare both dictionaries.

Time Complexity: O(n)
Space Complexity: O(1)  (since alphabet size is limited)
"""

def isAnagram(s, t):
    if len(s) != len(t):
        return False
    from collections import Counter
    return Counter(s) == Counter(t)
