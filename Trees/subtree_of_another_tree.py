from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Search the big tree: if the current node matches subRoot exactly, done.
        # Otherwise recurse into root's left and right subtrees.
        if not subRoot:
            return True
        if not root:
            return False
        if self.sameTree(root, subRoot):
            return True
        return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))

    def sameTree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Exact structural + value equality of two trees.
        if not root and not subRoot:
            return True
        if root and subRoot and root.val == subRoot.val:
            return (self.sameTree(root.left, subRoot.left) and self.sameTree(root.right, subRoot.right))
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

    # paired level-order lists (root, subRoot) -> expected isSubtree
    test_cases = [
        (([3, 4, 5, 1, 2], [4, 1, 2]), True),
        (([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]), False),
        (([1, 1], [1]), True),
        (([], [1]), False),
        (([1, 2, 3], []), True),
    ]

    for i, ((root_values, sub_values), expected) in enumerate(test_cases):
        root, sub = build_tree(root_values), build_tree(sub_values)
        res = out.isSubtree(root, sub)
        print(f"Test case {i + 1}: root={root_values}, subRoot={sub_values}")
        print("This is the result: ", res)
        print("Expected          : ", expected)
        print("  PASS" if res == expected else "  FAIL")
        print()