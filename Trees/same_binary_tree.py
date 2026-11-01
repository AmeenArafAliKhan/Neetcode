from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Recursively compare: same tree iff both empty, or both non-empty
        # with equal values and matching left & right subtrees.
        if not p and not q:
            return True
        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        return False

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

    # pairs of level-order lists -> expected same?
    test_cases = [
        (([1, 2, 3], [1, 2, 3]), True),
        (([1, 2], [1, None, 2]), False),
        (([1, 2, 1], [1, 1, 2]), False),
        (([], [1]), False),
        (([], []), True),
    ]

    for i, ((p_values, q_values), expected) in enumerate(test_cases):
        p, q = build_tree(p_values), build_tree(q_values)
        res = out.isSameTree(p, q)
        print(f"Test case {i + 1}: p={p_values}, q={q_values}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()