"""
42. Trapping Rain Water
困难
相关标签
premium lock icon
相关企业
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

 

Example 1:


Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
Example 2:

Input: height = [4,2,0,3,2,5]
Output: 9
 

Constraints:

n == height.length
1 <= n <= 2 * 104
0 <= height[i] <= 105
"""
# class Solution:
def trap(height: list[int]) -> int:
    prefix = []
    suffix = []
    height_length = len(height)
    #找前缀最大值
    premax = height[0]
    for i in range(height_length):
        if height[i] > premax:
            premax = height[i]
        prefix.append(premax)
    print(f"Debug: prefix is {prefix}")
    #找后缀最大值
    reversed_height = list(reversed(height))
    sufmax = reversed_height[0]
    for j in range(height_length):
        if reversed_height[j] > sufmax:
            sufmax = reversed_height[j]
        suffix.append(sufmax)
    print(f"Debug: reversed_suffix is {suffix}")
    suffix.reverse()
    print(f"Debug: suffix is {suffix}")
    #计算接的水
    waters = 0
    for s in range(height_length):
        minus = min(suffix[s], prefix[s]) - height[s]
        if minus > 0:
            waters += minus
    return waters


def trapDoublePointer(height: list[int]) -> int:
    left = 0
    right = len(height) - 1
    premax = height[0]
    sufmax = height[right]
    waters = 0
    while left <= right:
        if height[left] > premax:
            premax = height[left]
        if height[right] > sufmax:
            sufmax = height[right]
        if premax < sufmax:
            waters =  waters + premax - height[left]
            left += 1
        else:
            waters =  waters + sufmax - height[right]
            right -= 1
    return waters
h = [0,1,0,2,1,0,1,3,2,1,2,1]
waters = trapDoublePointer(h)
print(waters)