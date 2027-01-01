# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        result = []

        def visit(node):
            if not node:
                result.append("N")
                return

            result.append(str(node.val))
            visit(node.left)
            visit(node.right)

        visit(root)
        return ",".join(result)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = data.split(",")
        self.count = 0

        def build():
            value = values[self.count]
            self.count += 1

            if value == "N":
                return None

            node = TreeNode(int(value))
            node.left = build()
            node.right = build()
            return node

        return build()