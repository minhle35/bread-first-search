# Definition for a binary tree node.
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False

        queue = deque([(root, root.val)])

        while queue:
            node, curr_sum = queue.popleft()
            if not node.left and not node.right and curr_sum == targetSum:
                return True

            if node.left:
                queue.append((node.left, curr_sum + node.left.val))
            if node.right:
                queue.append((node.right, curr_sum + node.right.val))

        return False


if __name__ == "__main__":
    root = (
        TreeNode(
            val=5,
            left=TreeNode(
                val=4,
                left=TreeNode(val=11, left=TreeNode(val=7), right=TreeNode(val=2)),
            ),
            right=TreeNode(
                val=8,
                left=TreeNode(val=13),
                right=TreeNode(val=4, right=TreeNode(val=1)),
            ),
        ),
    )
    targetSum = 22
    sol = Solution().hasPathSum(root[0], targetSum)
    print(sol)
