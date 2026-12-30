# 904. Fruit Into Baskets
# 已解答
# 中等
# 相关标签
# premium lock icon
# 相关企业
# You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array fruits where fruits[i] is the type of fruit the ith tree produces.

# You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow:

# You only have two baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.
# Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right. The picked fruits must fit in one of your baskets.
# Once you reach a tree with fruit that cannot fit in your baskets, you must stop.
# Given the integer array fruits, return the maximum number of fruits you can pick.

 

# Example 1:

# Input: fruits = [1,2,1]
# Output: 3
# Explanation: We can pick from all 3 trees.
# Example 2:

# Input: fruits = [0,1,2,2]
# Output: 3
# Explanation: We can pick from trees [1,2,2].
# If we had started at the first tree, we would only pick from trees [0,1].
# Example 3:

# Input: fruits = [1,2,3,2,2]
# Output: 4
# Explanation: We can pick from trees [2,3,2,2].
# If we had started at the first tree, we would only pick from trees [1,2].
 

# Constraints:

# 1 <= fruits.length <= 105
# 0 <= fruits[i] < fruits.length

#[1,2,3,2,2,3,4,2,2,5,6]

# class Solution(object):
def totalFruit(fruits):
    """
    :type fruits: List[int]
    :rtype: int
    """
    count = {}
    max_pick = 0
    left = 0
    right = 0
    while right < len(fruits):
        count[fruits[right]] = count.get(fruits[right], 0) + 1
        right += 1
        while len(count.keys()) > 2:
            left_fruit = fruits[left]
            count[left_fruit] -= 1
            if count[left_fruit] == 0:
                del count[left_fruit]
            left += 1
        max_pick = max(max_pick, right - left)
    return max_pick


ipt1 = [3,3,3,1,2,1,1,2,3,3,4]
ipt2 = [0,1,2]
ipt3 = [1,2,1,3]
out = totalFruit(ipt3)
print(out)