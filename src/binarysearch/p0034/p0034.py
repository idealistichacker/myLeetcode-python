"""
示例 1：

输入：nums = [5,7,7,8,8,10], target = 8
输入：nums = [0,1,2,3,4,5]
输出：[3,4]
"""
# class Solution:
#     #[第一个>=8, 第一个<=9]  <:(>= x)-1
def firstBorE(nums: list[int], target: int):
    left = 0
    right = len(nums)-1
    while left <= right:
        mid = (left + right)//2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left


def searchRange(nums: list[int], target: int) -> list[int]:
    ini_start = -1
    int_end = 1

    start = firstBorE(nums, target)
    if start == len(nums) or nums[start] != target:
        return[-1, -1]
    end = firstBorE(nums, target + 1) - 1
    return [start, end]


