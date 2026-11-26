from collections import deque


# Представляє один вузол бінарного дерева.
class TreeNode:
    # Зберігає значення вузла та посилання на його дітей.
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Читає пари дітей для наявних батьків у порядку рівнів.
def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    parents = deque([root])
    remaining = iter(values)
    next(remaining)

    while parents:
        parent = parents.popleft()
        left = next(remaining, None)
        right = next(remaining, None)
        if left is not None:
            parent.left = TreeNode(left)
            parents.append(parent.left)
        if right is not None:
            parent.right = TreeNode(right)
            parents.append(parent.right)

    return root


if __name__ == "__main__":
    assert build_tree([]) is None
    assert build_tree([None]) is None
    root = build_tree([0, None, 2, 3])
    assert root.val == 0 and root.left is None
    assert root.right.val == 2 and root.right.right is None
    assert root.right.left.val == 3
    print("OK")
