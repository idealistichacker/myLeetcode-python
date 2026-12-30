# 404. Sum of Left Leaves
# 简单
# 相关标签
# premium lock icon
# 相关企业
# Given the root of a binary tree, return the sum of all left leaves.

# A leaf is a node with no children. A left leaf is a leaf that is the left child of another node.

 

# Example 1:


# Input: root = [3,9,20,null,null,15,7]
# Output: 24
# Explanation: There are two left leaves in the binary tree, with values 9 and 15 respectively.
# Example 2:

# Input: root = [1]
# Output: 0
 

# Constraints:

# The number of nodes in the tree is in the range [1, 1000].
# -1000 <= Node.val <= 1000

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        # def dfs(node, is_left) -> int:
        #     if node is None:
        #         return 0
        #     if is_left and node.left is None and node.right is None:
        #         return node.val
        #     return dfs(node.left, True) + dfs(node.right, False)
        # return dfs(root, False)
        if root is None:
            return 0
        total = 0
        #判断左子叶并返回值
        if root.left is not None:
            if root.left.left is None and root.left.right is None:
                total += root.left.val
        total += self.sumOfLeftLeaves(root.left)
        total += self.sumOfLeftLeaves(root.right)
        return total