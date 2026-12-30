# 617. Merge Two Binary Trees
# 简单
# 相关标签
# premium lock icon
# 相关企业
# You are given two binary trees root1 and root2.

# Imagine that when you put one of them to cover the other, some nodes of the two trees are overlapped while the others are not. You need to merge the two trees into a new binary tree. The merge rule is that if two nodes overlap, then sum node values up as the new value of the merged node. Otherwise, the NOT null node will be used as the node of the new tree.

# Return the merged tree.

# Note: The merging process must start from the root nodes of both trees.

 

# Example 1:


# Input: root1 = [1,3,2,5], root2 = [2,1,3,null,4,null,7]
# Output: [3,4,5,5,4,null,7]
# Example 2:

# Input: root1 = [1], root2 = [1,2]
# Output: [2,2]
 

# Constraints:

# The number of nodes in both trees is in the range [0, 2000].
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

class Solution:
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        if not root1 and not root2:
            return None
        if root1 and root2:
            return TreeNode(root1.val + root2.val, self.mergeTrees(root1.left, root2.left), self.mergeTrees(root1.right, root2.right))
        if root1 and not root2:
            return root1
        if not root1 and root2:
            return root2

        # #逻辑精简版:
        # if root1 is None: return root2
        # if root2 is None: return root1
        # return TreeNode(root1.val + root2.val,
        #     self.mergeTrees(root1.left, root2.left),    # 合并左子树
        #     self.mergeTrees(root1.right, root2.right))  # 合并右子树
    def mergeTreesDeep(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        if not root1:
            return copyTrees(root2)
        if not root2:
            return copyTrees(root1)
        return TreeNode(
            root1.val + root2.val,
            self.mergeTrees(root1.left, root2.left),
            self.mergeTrees(root1.right, root2.right)
        )

def copyTrees(root):
    if root is None:
        return None
    return TreeNode(root.val, copyTrees(root.left), copyTrees(root.right))

root1 = list_to_tree([1, None, 2, None, 3])
root2 = copyTrees(root1)
print(tree_to_list(root2))



# def mergeArray(l1, l2):
#     res = []
#     index1 = 0
#     index2 = 0
#     while index1 < len(l1) and index2 < len(l2):
#         if l1[index1] <= l2[index2]:
#             res.append(l1[index1])
#             index1 += 1
#         else:
#             res.append(l2[index2])
#             index2 += 1
#     res = res + l1[index1:] + l2[index2:]
#     return res

# l1 = [1,4,5,7,8]
# l2 = [0,1,2,3,4,5,6,8,9,11,12]
# print(mergeArray(l1, l2))
