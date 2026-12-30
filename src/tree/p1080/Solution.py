# 1080. Insufficient Nodes in Root to Leaf Paths
# 中等
# 相关标签
# premium lock icon
# 相关企业
# 提示
# Given the root of a binary tree and an integer limit, delete all insufficient nodes in the tree simultaneously, and return the root of the resulting binary tree.

# A node is insufficient if every root to leaf path intersecting this node has a sum strictly less than limit.

# A leaf is a node with no children.

 

# Example 1:


# Input: root = [1,2,3,4,-99,-99,7,8,9,-99,-99,12,13,-99,14], limit = 1
# Output: [1,2,3,4,null,null,7,8,9,null,14]
# Example 2:


# Input: root = [5,4,8,11,null,17,4,7,1,null,null,5,3], limit = 22
# Output: [5,4,8,11,null,17,4,7,null,null,null,5]
# Example 3:


# Input: root = [1,2,-3,-5,null,4,null], limit = -1
# Output: [1,null,-3,4]
 

# Constraints:

# The number of nodes in the tree is in the range [1, 5000].
# -105 <= Node.val <= 105
# -109 <= limit <= 109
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
    def sufficientSubset(self, root: TreeNode | None, limit: int) -> TreeNode | None:
        if not root:
            return None
        if not root.left and not root.right:
            if limit - root.val <= 0:
                return root
            else:
                return None
        root.left = self.sufficientSubset(root.left, limit - root.val)
        root.right =  self.sufficientSubset(root.right, limit - root.val)
        if not root.left and not root.right:
            return None
        else:
            return root
        