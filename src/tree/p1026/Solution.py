# 1026. Maximum Difference Between Node and Ancestor
# 中等
# 相关标签
# premium lock icon
# 相关企业
# 提示
# Given the root of a binary tree, find the maximum value v for which there exist different nodes a and b where v = |a.val - b.val| and a is an ancestor of b.

# A node a is an ancestor of b if either: any child of a is equal to b or any child of a is an ancestor of b.

 

# Example 1:


# Input: root = [8,3,10,1,6,null,14,null,null,4,7,13]
# Output: 7
# Explanation: We have various ancestor-node differences, some of which are given below :
# |8 - 3| = 5
# |3 - 7| = 4
# |8 - 1| = 7
# |10 - 13| = 3
# Among all possible differences, the maximum value of 7 is obtained by |8 - 1| = 7.
# Example 2:


# Input: root = [1,null,2,null,0,3]
# Output: 3
 

# Constraints:

# The number of nodes in the tree is in the range [2, 5000].
# 0 <= Node.val <= 105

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

#遍历每条路径找到每条路径上的最大值和最小值并相减即可
# class Solution:
def maxAncestorDiff(root: TreeNode | None) -> int:
    if root is None:
        return -1
    collect = []
    def helper(root, maxv, minv):
        if not root:
            return
        maxv = max(maxv, root.val)
        minv = min(minv, root.val)
        if not root.left and not root.right:
            res_temp = abs(maxv - minv)
            collect.append(res_temp)
            return
        helper(root.left, maxv, minv)
        helper(root.right, maxv, minv)
    helper(root, root.val, root.val)
    print(collect)
    return max(collect)

input = list_to_tree([1,None,2,None,0,3])
output = maxAncestorDiff(input)
print(output)

#精简版：
# 1. collect 列表是个“多余的仓库”
# 你把每条路径算出来的差值全都塞进 collect 列表，最后再 max(collect)。这就像每次称体重都非要买个新本子记下来，最后再翻一遍找最重的——白白多占了 $O(N)$ 的额外空间（满二叉树有一半都是叶子节点）。
# 其实让 helper 直接返回当前子树能拿到的最大差值，左右子树一 PK 取 max，连 collect 都不用建，空间复杂度直接压到纯递归栈的 $O(H)$（树的高度）！

# 2. abs(maxv - minv) 属于“心理安慰型代码”
# maxv 和 minv 都是从 root.val 出发的，一个只增不减，一个只减不增，maxv >= minv 是铁打的定律，相减绝对不可能是负数，abs() 直接删掉就行~

# 3. 叶子节点特判可以再砍一刀
# 你现在是在 if not root.left and not root.right: 的时候结算。其实只要直接等它走到空节点 if not node: return maxv - minv 再结算，代码能瞬间清爽好几行！

# 4. 老毛病复发 + 新坑（变量名遮蔽 Variable Shadowing）

# 上次刚敲过黑板，def helper(root, ...) 又把外层的 root 遮蔽啦！改成 node 吧~
# 测试代码里写了 input = list_to_tree(...)，这直接把 Python 内置的 input() 函数给覆盖掉了！平时写着玩没事，写大项目容易埋雷，建议改成 tree = ...。
# （小贴士：交到 LeetCode 前记得删掉 print(collect)，大量 I/O 输出会拖慢你的运行时间击败率哦！）

# class Solution:
#     def maxAncestorDiff(self, root: TreeNode | None) -> int:
#         def dfs(node: TreeNode | None, maxv: int, minv: int) -> int:
#             if not node:
#                 return maxv - minv
            
#             maxv = max(maxv, node.val)
#             minv = min(minv, node.val)
            
#             return max(dfs(node.left, maxv, minv), dfs(node.right, maxv, minv))
            
#         return dfs(root, root.val, root.val) if root else 0
