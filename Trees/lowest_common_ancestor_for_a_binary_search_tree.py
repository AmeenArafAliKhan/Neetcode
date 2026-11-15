from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # BST property: walk down from root. If both p and q are greater, go right;
        # if both smaller, go left; otherwise we've hit the LCA (one of p/q on each
        # side, or current node is p/q itself).
        curr = root
        while curr:
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            else:
                return curr
        return None  # unreachable for valid inputs

# Build a BST from a level-order list (None marks a missing child).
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

# Find the node with a given value in the BST.
def find_node(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    while root:
        if val == root.val:
            return root
        elif val < root.val:
            root = root.left
        else:
            root = root.right
    return None

if __name__ == "__main__":
    out = Solution()

    # level-order BST, p value, q value -> expected LCA value
    test_cases = [
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
        ([2, 1], 2, 1, 2),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 9, 6),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5, 4),
    ]

    for i, (b, p_val, q_val, expected) in enumerate(test_cases):
        root = build_tree(b)
        p, q = find_node(root, p_val), find_node(root, q_val)
        res = out.lowestCommonAncestor(root, p, q)
        res_val = res.val if res else None
        print(f"Test case {i + 1}: tree={b}, p={p_val}, q={q_val}")
        print("This is the result: ", res_val)
        print("Expected          : ", expected)
        print("  PASS" if res_val == expected else "  FAIL")
        print()