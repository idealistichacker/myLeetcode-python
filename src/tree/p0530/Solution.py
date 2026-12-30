# 530. Minimum Absolute Difference in BST
# 简单
# 相关标签
# premium lock icon
# 相关企业
# Given the root of a Binary Search Tree (BST), return the minimum absolute difference between the values of any two different nodes in the tree.

 

# Example 1:


# Input: root = [4,2,6,1,3]
# Output: 1
# Example 2:


# Input: root = [1,0,48,null,null,12,49]
# Output: 1
 

# Constraints:

# The number of nodes in the tree is in the range [2, 104].
# 0 <= Node.val <= 105
 

# Note: This question is the same as 783: https://leetcode.com/problems/minimum-distance-between-bst-nodes/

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

class Solution:
    def getMaxmumDifference(self, root: Optional[TreeNode]) -> int:
        def dfsr(root):
            if not root.right:
                return root.val
            if not root.left and not root.right:
                return root.val
            return dfsr(root.right)
        def dfsl(root):
            if not root.left:
                return root.val
            if not root.left and not root.right:
                return root.val
            return dfsl(root.left)
        if root:
            r = dfsr(root)
            l = dfsl(root)
            max_difference = r - l
        return max_difference
    
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        prev = None
        min_diff = inf
        def dfs(root):
            nonlocal prev, min_diff
            if not root:
                return
            dfs(root.left)
            if prev is not None:
                min_diff = min(min_diff, root.val - prev)
            prev = root.val
            dfs(root.right)

        dfs(root)
        return int(min_diff)



        
ipt = list_to_tree([1,0,48,None,None,12,49])
out = Solution().getMinimumDifference(ipt)
print(out)