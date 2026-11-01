from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Diameter = longest path between any two nodes (in edges).
        # Post-order DFS: each node returns its height (1 + max child height),
        # while updating res with left + right (path passing through this node).
        res = 0
        def dfs(curr):
            if not curr:
                return 0
            left = dfs(curr.left)
            right = dfs(curr.right)
            nonlocal res
            res = max(res, left + right)
            return 1 + max(left, right)
        dfs(root)
        return res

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

if __name__ == "__main__":
    out = Solution()

    # level-order lists -> expected diameter (in edges)
    test_cases = [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2], 1),
        ([], 0),
        ([1], 0),
        ([1, 2, 3, None, 4, None, 5], 4),
    ]

    for i, (values, expected) in enumerate(test_cases):
        root = build_tree(values)
        res = out.diameterOfBinaryTree(root)
        print(f"Test case {i + 1}: {values}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()