# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        position = {}
        for i in range(len(inorder)):
            position[inorder[i]] = i

        self.count = 0

        def build(start, end):
            if start > end:
                return None

            root = TreeNode(preorder[self.count])
            mid = position[preorder[self.count]]

            self.count = self.count + 1

            root.left = build(start, mid -1)
            root.right = build(mid+1, end)

            return root

        return build(0, len(inorder) -1)


