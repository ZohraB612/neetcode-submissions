# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0

        def visit(node, biggest):
            if not node:
                return
            
            if node.val >= biggest:
                self.count += 1

            biggest = max(biggest, node.val)

            visit(node.left, biggest)
            visit(node.right, biggest)

        visit(root, root.val)
        return self.count