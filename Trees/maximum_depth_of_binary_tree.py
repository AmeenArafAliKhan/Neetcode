from typing import List, Optional
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepthRecursive(self, root: Optional[TreeNode]) -> int:
        # 1. Recursive DFS — go down each branch, depth = 1 + max(left, right).
        if not root:
            return 0
        return 1 + max(self.maxDepthRecursive(root.left), self.maxDepthRecursive(root.right))

    def maxDepthBFS(self, root: Optional[TreeNode]) -> int:
        # 2. BFS (level order) — count how many levels the queue drains.
        if not root:
            return 0
        q = deque([root])
        level = 0
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            level += 1
        return level

    def maxDepthIterative(self, root: Optional[TreeNode]) -> int:
        # 3. Iterative DFS — explicit stack of [node, depth], track the max.
        if not root:
            return 0
        stack = [[root, 1]]
        res = 0
        while stack:
            node, depth = stack.pop()
            if node:
                res = max(res, depth)
                stack.append([node.left, depth + 1])
                stack.append([node.right, depth + 1])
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

    # level-order lists -> expected max depth
    test_cases = [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
        ([], 0),
        ([1], 1),
        ([1, 2, 3, 4, None, None, 5], 3),
    ]

    for i, (values, expected) in enumerate(test_cases):
        root = build_tree(values)
        r = out.maxDepthRecursive(root)
        b = out.maxDepthBFS(root)
        it = out.maxDepthIterative(root)
        print(f"Test case {i + 1}: {values}")
        print(f"  Recursive DFS : {r}")
        print(f"  BFS           : {b}")
        print(f"  Iterative DFS : {it}")
        print(f"  Expected      : {expected}")
        ok = (r == b == it == expected)
        print("  PASS" if ok else "  FAIL")
        print()