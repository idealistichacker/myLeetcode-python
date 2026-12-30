# 987. Vertical Order Traversal of a Binary Tree
# 困难
# 相关标签
# premium lock icon
# 相关企业
# Given the root of a binary tree, calculate the vertical order traversal of the binary tree.

# For each node at position (row, col), its left and right children will be at positions (row + 1, col - 1) and (row + 1, col + 1) respectively. The root of the tree is at (0, 0).

# The vertical order traversal of a binary tree is a list of top-to-bottom orderings for each column index starting from the leftmost column and ending on the rightmost column. There may be multiple nodes in the same row and same column. In such a case, sort these nodes by their values.

# Return the vertical order traversal of the binary tree.

 

# Example 1:


# Input: root = [3,9,20,null,null,15,7]
# Output: [[9],[3,15],[20],[7]]
# Explanation:
# Column -1: Only node 9 is in this column.
# Column 0: Nodes 3 and 15 are in this column in that order from top to bottom.
# Column 1: Only node 20 is in this column.
# Column 2: Only node 7 is in this column.
# Example 2:


# Input: root = [1,2,3,4,5,6,7]
# Output: [[4],[2],[1,5,6],[3],[7]]
# Explanation:
# Column -2: Only node 4 is in this column.
# Column -1: Only node 2 is in this column.
# Column 0: Nodes 1, 5, and 6 are in this column.
#           1 is at the top, so it comes first.
#           5 and 6 are at the same position (2, 0), so we order them by their value, 5 before 6.
# Column 1: Only node 3 is in this column.
# Column 2: Only node 7 is in this column.
# Example 3:


# Input: root = [1,2,3,4,6,5,7]
# Output: [[4],[2],[1,5,6],[3],[7]]
# Explanation:
# This case is the exact same as example 2, but with nodes 5 and 6 swapped.
# Note that the solution remains the same since 5 and 6 are in the same location and should be ordered by their values.
 

# Constraints:

# The number of nodes in the tree is in the range [1, 1000].
# 0 <= Node.val <= 1000
# Definition for a binary tree node.
# data = {1: [5, 6, 7], -5: [345, 5]}
# s_data = sorted(data, key=lambda d : d)
# print(s_data)
# x = {}
# x[3] = 1
# print(x)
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

# class Solution:
def verticalTraversal(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    x_axis = {}
    def helper(root, x, y):
        nonlocal x_axis
        if root is None:
            return
        if x in x_axis:
            x_axis[x].append((y, root.val))
        else:
            x_axis[x] = [(y, root.val)]
        helper(root.left, x-1, y+1)
        helper(root.right, x+1, y+1)
    helper(root, 0, 0)
    s = sorted(x_axis.items())
    print(s)
    return [[val for y, val in sorted(res[1])] for res in s]
# tree1 = [3,1,4,0,2,2]
tree2 = [3,9,20,None,None,15,7]
root = list_to_tree(tree2)
res = verticalTraversal(root)
print(res)

# t = [(1,1,1),(1,1,2),(1,1,3)]
# res = [(row, col) for row, col, val in t]
# print(res)