from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # DFS threading a valid (left, right) bound down each branch: every node
        # must fall strictly inside its bounds, then each child tightens one side.
        def dfs(node, left, right):
            if not node:
                return True
            if not (node.val < right and node.val > left):
                return False
            return (
                dfs(node.left, left, node.val) and
                dfs(node.right, node.val, right)
            )
        return dfs(root, float("-inf"), float("inf"))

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

    # level-order lists -> expected validity
    test_cases = [
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),  # right child 3 < root 5
        ([5, 4, 6, None, None, 3, 7], False),  # deep right value 3 < 5
        ([], True),
        ([1], True),
        ([2, 2, 2], False),
    ]

    for i, (values, expected) in enumerate(test_cases):
        root = build_tree(values)
        res = out.isValidBST(root)
        print(f"Test case {i + 1}: {values}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()