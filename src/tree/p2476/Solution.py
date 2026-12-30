# 2476. Closest Nodes Queries in a Binary Search Tree
# 中等
# 相关标签
# premium lock icon
# 相关企业
# 提示
# You are given the root of a binary search tree and an array queries of size n consisting of positive integers.

# Find a 2D array answer of size n where answer[i] = [mini, maxi]:

# mini is the largest value in the tree that is smaller than or equal to queries[i]. If a such value does not exist, add -1 instead.
# maxi is the smallest value in the tree that is greater than or equal to queries[i]. If a such value does not exist, add -1 instead.
# Return the array answer.

 

# Example 1:


# Input: root = [6,2,13,1,4,9,15,null,null,null,null,null,null,14], queries = [2,5,16]
# Output: [[2,2],[4,6],[15,-1]]
# Explanation: We answer the queries in the following way:
# - The largest number that is smaller or equal than 2 in the tree is 2, and the smallest number that is greater or equal than 2 is still 2. So the answer for the first query is [2,2].
# - The largest number that is smaller or equal than 5 in the tree is 4, and the smallest number that is greater or equal than 5 is 6. So the answer for the second query is [4,6].
# - The largest number that is smaller or equal than 16 in the tree is 15, and the smallest number that is greater or equal than 16 does not exist. So the answer for the third query is [15,-1].
# Example 2:


# Input: root = [4,null,9], queries = [3]
# Output: [[-1,4]]
# Explanation: The largest number that is smaller or equal to 3 in the tree does not exist, and the smallest number that is greater or equal to 3 is 4. So the answer for the query is [-1,4].
 

# Constraints:

# The number of nodes in the tree is in the range [2, 105].
# 1 <= Node.val <= 106
# n == queries.length
# 1 <= n <= 105
# 1 <= queries[i] <= 106

from __future__ import annotations
from math import inf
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

