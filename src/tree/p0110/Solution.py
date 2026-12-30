# 110. Balanced Binary Tree
# 简单
# 相关标签
# premium lock icon
# 相关企业
# Given a binary tree, determine if it is height-balanced.

 

# Example 1:


# Input: root = [3,9,20,null,null,15,7]
# Output: true
# Example 2:


# Input: root = [1,2,2,3,3,null,null,4,4]
# Output: false
# Example 3:

# Input: root = []
# Output: true
 

# Constraints:

# The number of nodes in the tree is in the range [0, 5000].
# -104 <= Node.val <= 104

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

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs_height(node):
            if node is None:
                return 0
            left_height = dfs_height(node.left)
            if left_height == -1:
                return -1
            right_height = dfs_height(node.right)
            if right_height == -1 or abs(left_height - right_height) > 1:
                return -1
            return max(left_height, right_height) + 1
        return dfs_height(root) != -1

        # if root is None:
        #     return True
        # def dfs_height(node):
        #     if node is None:
        #         return 0
        #     return max(dfs_height(node.left), dfs_height(node.right)) + 1
        # left_height = dfs_height(root.left)
        # right_height = dfs_height(root.right)
        # if abs(left_height - right_height) > 1:
        #     return False
        # return self.isBalanced(root.left) and self.isBalanced(root.right)