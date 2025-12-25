"""
Problem: Best Time to Buy and Sell Stock
Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Category: Arrays / Dynamic Strategy
Author: Ghazal Norouzi

Description:
You are given an array prices where prices[i] is the price of a stock on the i-th day.
Find the maximum profit you can achieve from a single buy and sell transaction.
If you cannot achieve any profit, return 0.

Approach:
1. Track the minimum price so far.
2. For each day, compute potential profit = price - min_price.
3. Update max_profit if current profit is higher.

Time Complexity: O(n)
Space Complexity: O(1)
"""
class Solution:
    def maxProfit(self, prices):
        min_price = prices[0]
        max_profit = 0
        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit
        return max_profit