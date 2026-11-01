from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        # tmp = root.left
        # root.left = root.right
        # root.right = tmp
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

# Build a tree from a level-order list (None marks a missing child).
def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root

# Serialize a tree back to a level-order list for comparison.
def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            res.append(None)
    # Trim trailing None values.
    while res and res[-1] is None:
        res.pop()
    return res

if __name__ == "__main__":
    out = Solution()

    test_cases = [
        [4, 2, 7, 1, 3, 6, 9],
        [2, 1, 3],
        [],
        [1],
    ]

    for i, values in enumerate(test_cases):
        root = build_tree(values)
        res = out.invertTree(root)
        print(f"Test case {i + 1}: {values}")
        print("This is the result: ", tree_to_list(res))
        print()