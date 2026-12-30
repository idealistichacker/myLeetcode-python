# 965. Univalued Binary Tree
# 简单
# 相关标签
# premium lock icon
# 相关企业
# A binary tree is uni-valued if every node in the tree has the same value.

# Given the root of a binary tree, return true if the given tree is uni-valued, or false otherwise.

 

# Example 1:


# Input: root = [1,1,1,1,1,null,1]
# Output: true
# Example 2:


# Input: root = [2,2,2,5,2]
# Output: false
 

# Constraints:

# The number of nodes in the tree is in the range [1, 100].
# 0 <= Node.val < 100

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

class Solution:
    def isUnivalTree(self, root: Optional[TreeNode]) -> bool:
        def helper(node, val):
            if node is None:
                return True
            if node.val != val:
                return False
            return helper(node.left, val) and helper(node.right, val)
        return helper(root, root.val)