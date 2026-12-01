# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    diameter = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.treeHeight(root)
        return self.diameter

    def treeHeight(self, node: Optional[TreeNode]) -> int:
        if not node:
            return -1
        leftHeight = self.treeHeight(node.left)
        rightHeight = self.treeHeight(node.right)
        self.diameter = max(self.diameter, 2 + leftHeight + rightHeight)
        return 1 + max(leftHeight, rightHeight)

