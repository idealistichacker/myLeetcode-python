# 1372. Longest ZigZag Path in a Binary Tree
# 中等
# 相关标签
# premium lock icon
# 相关企业
# 提示
# You are given the root of a binary tree.

# A ZigZag path for a binary tree is defined as follow:

# Choose any node in the binary tree and a direction (right or left).
# If the current direction is right, move to the right child of the current node; otherwise, move to the left child.
# Change the direction from right to left or from left to right.
# Repeat the second and third steps until you can't move in the tree.
# Zigzag length is defined as the number of nodes visited - 1. (A single node has a length of 0).

# Return the longest ZigZag path contained in that tree.

 

# Example 1:


# Input: root = [1,null,1,1,1,null,null,1,1,null,1,null,null,null,1]
# Output: 3
# Explanation: Longest ZigZag path in blue nodes (right -> left -> right).
# Example 2:


# Input: root = [1,1,1,null,1,null,null,1,1,null,1]
# Output: 4
# Explanation: Longest ZigZag path in blue nodes (left -> right -> left -> right).
# Example 3:

# Input: root = [1]
# Output: 0
 

# Constraints:

# The number of nodes in the tree is in the range [1, 5 * 104].
# 1 <= Node.val <= 100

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

class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        max_zz = 0
        def dfs(root, ctn, goLeft):
            nonlocal max_zz
            if not root:
                return
            max_zz = max(max_zz, ctn)
            if goLeft:
                dfs(root.right, ctn + 1, False)
                dfs(root.left, 1, True)
            else:
                dfs(root.left, ctn + 1, True)
                dfs(root.right, 1, False)
        dfs(root, 0, True)
        return max_zz
        # max_lz = 0
        # def dfs(root):
        #     nonlocal max_lz
        #     if root is None:
        #         return (-1, -1)
        #     ll, lr = dfs(root.left)
        #     rl, rr = dfs(root.right)
        #     current_left = lr + 1
        #     current_right = rl + 1
        #     max_lz = max(max_lz, current_left, current_right)
        #     return (current_left, current_right)
        # dfs(root)
        # return max_lz
        