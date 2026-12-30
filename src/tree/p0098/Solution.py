# 98. Validate Binary Search Tree
# 中等
# 相关标签
# premium lock icon
# 相关企业
# Given the root of a binary tree, determine if it is a valid binary search tree (BST).

# A valid BST is defined as follows:

# The left subtree of a node contains only nodes with keys strictly less than the node's key.
# The right subtree of a node contains only nodes with keys strictly greater than the node's key.
# Both the left and right subtrees must also be binary search trees.
 

# Example 1:


# Input: root = [2,1,3]
# Output: true
# Example 2:


# Input: root = [5,1,4,null,null,3,6]
# Output: false
# Explanation: The root node's value is 5 but its right child's value is 4.
 

# Constraints:

# The number of nodes in the tree is in the range [1, 104].
# -231 <= Node.val <= 231 - 1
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

#后序遍历
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node: TreeNode | None) -> tuple[float, float]:
            if not node:
                return inf, -inf  # 空节点：万能放行哨兵
            l_min, l_max = dfs(node.left)
            r_min, r_max = dfs(node.right)
            x = node.val
            if x <= l_max or x >= r_min:
                return -inf, inf  # ← 留给你填空！
            # 前面已确保 l_max < x < r_min，合并范围只需比这俩
            return min(l_min, x), max(r_max, x)

        return dfs(root)[0] != -inf

        #前序遍历
# class Solution:
#     def isValidBST(self, root: TreeNode | None, left = -inf, right = inf) -> bool:
        # if not root:
        #     return True
        # return left < root.val < right and self.isValidBST(root.left, left, root.val) and self.isValidBST(root.right, root.val, right)
    