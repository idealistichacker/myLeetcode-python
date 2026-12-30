# 508. Most Frequent Subtree Sum
# 中等
# 相关标签
# premium lock icon
# 相关企业
# Given the root of a binary tree, return the most frequent subtree sum. If there is a tie, return all the values with the highest frequency in any order.

# The subtree sum of a node is defined as the sum of all the node values formed by the subtree rooted at that node (including the node itself).

 

# Example 1:


# Input: root = [5,2,-3]
# Output: [2,-3,4]
# Example 2:


# Input: root = [5,2,-5]
# Output: [2]
 

# Constraints:

# The number of nodes in the tree is in the range [1, 104].
# -105 <= Node.val <= 105

from __future__ import annotations
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def list_to_tree(values: list[int | None]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        # 当前节点的左孩子
        if index < len(values) and values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)
        index += 1

        # 当前节点的右孩子
        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)
        index += 1

    return root

def tree_to_list(root:Optional[TreeNode]) -> list[int | None]:
    if root is None:
        return []
    res = []
    dequeue = deque([root])
    valid = 0
    while dequeue:
        node = dequeue.popleft()
        if node:
            res.append(node.val)
            valid = len(res)
            dequeue.append(node.left)
            dequeue.append(node.right)
        else:
            res.append(None)
    return res[:valid]
    #事后修剪:
    while res[-1] is None:
        res.pop()
def copyTrees(root):
    if root is None:
        return None
    return TreeNode(root.val, copyTrees(root.left), copyTrees(root.right))

# class Solution:
def findFrequentTreeSum(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    frequency = {}
    def helper(root):
        nonlocal frequency
        if root is None:
            return 0
        if not root.left and not root.right:
            value = root.val
        else:
            value = root.val + helper(root.left) + helper(root.right)
        frequency[value] = frequency.get(value, 0) + 1
        return value
    helper(root)
    max_fre = max(frequency.values())
    res = [k for k,v in frequency.items() if v == max_fre]
    return res

#以下为简洁版：
# from collections import Counter

# class Solution:
#     def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
#         if not root:
#             return []
        
#         freq = Counter()
        
#         def dfs(node: TreeNode | None) -> int:
#             if not node:
#                 return 0
#             # 后序遍历：左 + 右 + 自己
#             curr_sum = node.val + dfs(node.left) + dfs(node.right)
#             freq[curr_sum] += 1
#             return curr_sum
        
#         dfs(root)
#         max_freq = max(freq.values())
#         return [s for s, count in freq.items() if count == max_freq]


input = list_to_tree([1,1])

output = findFrequentTreeSum(input)
print(output)
