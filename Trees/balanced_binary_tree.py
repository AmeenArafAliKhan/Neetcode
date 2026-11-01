from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Post-order DFS carrying [balanced?, height] up the tree.
        # A node is balanced if both children are balanced and their heights
        # differ by at most 1; its height = 1 + max(left, right) height.
        def dfs(root):
            if not root:
                return [True, 0]
            left, right = dfs(root.left), dfs(root.right)
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1
            return [balanced, 1 + max(left[1], right[1])]
        return dfs(root)[0]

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

    # level-order lists -> expected balanced?
    test_cases = [
        ([3, 9, 20, None, None, 15, 7], True),
        ([1, 2, 2, 3, 3, None, None, 4, 4], False),
        ([], True),
        ([1], True),
        # Height-balanced but not complete: subtree heights differ by >1 from root's sibling.
        ([1, 2, 3, 4, 5, None, None, 6, 7, None, None, 8], False),
    ]

    for i, (values, expected) in enumerate(test_cases):
        root = build_tree(values)
        res = out.isBalanced(root)
        print(f"Test case {i + 1}: {values}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()