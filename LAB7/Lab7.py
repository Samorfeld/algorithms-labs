class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def minimum(self, node):
        while node.left is not None:
            node = node.left
        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        elif node.left is not None and node.right is not None:
            node.key = self.minimum(node.right).key
            node.right = self._delete(node.right, node.key)
        else:
            if node.left is not None:
                node = node.left
            elif node.right is not None:
                node = node.right
            else:
                node = None
        return node


class RBNode:
    def __init__(self, key, color="RED", left=None, right=None, parent=None):
        self.key = key
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent


class RBTree:
    def __init__(self):
        self.NIL = RBNode(None, color="BLACK")
        self.NIL.left = self.NIL
        self.NIL.right = self.NIL
        self.NIL.parent = self.NIL
        self.root = self.NIL

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left is not self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.NIL:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right is not self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent is self.NIL:
            self.root = x
        elif y is y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def insert(self, key):
        z = RBNode(key, color="RED", left=self.NIL, right=self.NIL)
        y = self.NIL
        x = self.root
        while x is not self.NIL:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right
        z.parent = y
        if y is self.NIL:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        print(f"Вставка {key} у ЧЧД:")
        self._insert_fixup(z)
        self.print_structure()

    def _insert_fixup(self, z):
        while z.parent.color == "RED":
            if z.parent is z.parent.parent.left:
                u = z.parent.parent.right
                if u.color == "RED":
                    print(f"  Випадок 1 (дядько {u.key} червоний): перефарбування {z.parent.key}, {u.key} -> Ч, {z.parent.parent.key} -> ЧР")
                    z.parent.color = "BLACK"
                    u.color = "BLACK"
                    z.parent.parent.color = "RED"
                    z = z.parent.parent
                else:
                    if z is z.parent.right:
                        print(f"  Випадок 3 (кут): лівий поворот навколо {z.parent.key}")
                        z = z.parent
                        self.left_rotate(z)
                    print(f"  Випадок 2/3 (пряма): перефарбування {z.parent.key} -> Ч, {z.parent.parent.key} -> ЧР та правий поворот навколо {z.parent.parent.key}")
                    z.parent.color = "BLACK"
                    z.parent.parent.color = "RED"
                    self.right_rotate(z.parent.parent)
            else:
                u = z.parent.parent.left
                if u.color == "RED":
                    print(f"  Випадок 1 (дядько {u.key} червоний): перефарбування {z.parent.key}, {u.key} -> Ч, {z.parent.parent.key} -> ЧР")
                    z.parent.color = "BLACK"
                    u.color = "BLACK"
                    z.parent.parent.color = "RED"
                    z = z.parent.parent
                else:
                    if z is z.parent.left:
                        print(f"  Випадок 3 (кут): правий поворот навколо {z.parent.key}")
                        z = z.parent
                        self.right_rotate(z)
                    print(f"  Випадок 2/3 (пряма): перефарбування {z.parent.key} -> Ч, {z.parent.parent.key} -> ЧР та лівий поворот навколо {z.parent.parent.key}")
                    z.parent.color = "BLACK"
                    z.parent.parent.color = "RED"
                    self.left_rotate(z.parent.parent)
        self.root.color = "BLACK"

    def search(self, key):
        curr = self.root
        while curr is not self.NIL and curr.key != key:
            if key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return curr

    def minimum(self, node):
        while node.left is not self.NIL:
            node = node.left
        return node

    def _transplant(self, u, v):
        if u.parent is self.NIL:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key):
        z = self.search(key)
        if z is self.NIL:
            return
        print(f"Видалення {key} ({z.color}) із ЧЧД:")
        y = z
        y_orig_color = y.color
        if z.left is self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right is self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_orig_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_orig_color == "BLACK":
            self._delete_fixup(x)
        self.print_structure()

    def _delete_fixup(self, x):
        while x is not self.root and x.color == "BLACK":
            if x is x.parent.left:
                b = x.parent.right
                if b.color == "RED":
                    print(f"  Випадок 4: лівий поворот навколо {x.parent.key}, перефарбування {b.key} -> Ч, {x.parent.key} -> ЧР")
                    b.color = "BLACK"
                    x.parent.color = "RED"
                    self.left_rotate(x.parent)
                    b = x.parent.right
                if b.left.color == "BLACK" and b.right.color == "BLACK":
                    print(f"  Випадок 1/5: перефарбування брата {b.key} -> ЧР, перехід до батька {x.parent.key}")
                    b.color = "RED"
                    x = x.parent
                else:
                    if b.right.color == "BLACK":
                        print(f"  Випадок 3: правий поворот навколо {b.key}, перефарбування {b.left.key} -> Ч, {b.key} -> ЧР")
                        b.left.color = "BLACK"
                        b.color = "RED"
                        self.right_rotate(b)
                        b = x.parent.right
                    print(f"  Випадок 2: лівий поворот навколо {x.parent.key}, обмін кольорами {x.parent.key} і {b.key}, {b.right.key} -> Ч")
                    b.color = x.parent.color
                    x.parent.color = "BLACK"
                    b.right.color = "BLACK"
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                b = x.parent.left
                if b.color == "RED":
                    print(f"  Випадок 4 (сим.): правий поворот навколо {x.parent.key}, перефарбування {b.key} -> Ч, {x.parent.key} -> ЧР")
                    b.color = "BLACK"
                    x.parent.color = "RED"
                    self.right_rotate(x.parent)
                    b = x.parent.left
                if b.right.color == "BLACK" and b.left.color == "BLACK":
                    print(f"  Випадок 1/5 (сим.): перефарбування брата {b.key} -> ЧР, перехід до батька {x.parent.key}")
                    b.color = "RED"
                    x = x.parent
                else:
                    if b.left.color == "BLACK":
                        print(f"  Випадок 3 (сим.): лівий поворот навколо {b.key}, перефарбування {b.right.key} -> Ч, {b.key} -> ЧР")
                        b.right.color = "BLACK"
                        b.color = "RED"
                        self.left_rotate(b)
                        b = x.parent.left
                    print(f"  Випадок 2 (сим.): правий поворот навколо {x.parent.key}, обмін кольорами {x.parent.key} і {b.key}, {b.left.key} -> Ч")
                    b.color = x.parent.color
                    x.parent.color = "BLACK"
                    b.left.color = "BLACK"
                    self.right_rotate(x.parent)
                    x = self.root
        x.color = "BLACK"

    def black_height(self):
        h = 0
        curr = self.root
        while curr is not self.NIL:
            if curr.color == "BLACK":
                h += 1
            curr = curr.left
        return h

    def print_structure(self):
        lines = []
        self._format_tree(self.root, "", True, lines)
        print("\n".join(lines))

    def _format_tree(self, node, prefix, is_tail, lines):
        if node is self.NIL:
            return
        tag = "Ч" if node.color == "BLACK" else "ЧР"
        lines.append(f"{prefix}{'└── ' if is_tail else '├── '}{node.key}({tag})")
        children = []
        if node.left is not self.NIL:
            children.append(("L", node.left))
        if node.right is not self.NIL:
            children.append(("R", node.right))
        for idx, (side, child) in enumerate(children):
            last = idx == len(children) - 1
            child_prefix = prefix + ("    " if is_tail else "│   ")
            self._format_sub(child, side, child_prefix, last, lines)

    def _format_sub(self, node, side, prefix, is_tail, lines):
        tag = "Ч" if node.color == "BLACK" else "ЧР"
        lines.append(f"{prefix}{'└── ' if is_tail else '├── '}[{side}] {node.key}({tag})")
        children = []
        if node.left is not self.NIL:
            children.append(("L", node.left))
        if node.right is not self.NIL:
            children.append(("R", node.right))
        for idx, (c_side, child) in enumerate(children):
            self._format_sub(child, c_side, prefix + ("    " if is_tail else "│   "), idx == len(children) - 1, lines)


def inorder_with_stack(node, stack, result, trace, nil=None):
    if node is not nil:
        stack.append(node.key)
        trace.append(list(stack))
        if node.left is not nil:
            inorder_with_stack(node.left, stack, result, trace, nil)
            trace.append(list(stack))
        result.append(node.key)
        if node.right is not nil:
            inorder_with_stack(node.right, stack, result, trace, nil)
            trace.append(list(stack))
        stack.pop()


def preorder(node, result, nil=None):
    if node is not nil:
        result.append(node.key)
        preorder(node.left, result, nil)
        preorder(node.right, result, nil)


def postorder(node, result, nil=None):
    if node is not nil:
        postorder(node.left, result, nil)
        postorder(node.right, result, nil)
        result.append(node.key)


def tree_height(node, nil=None):
    if node is nil:
        return 0
    return 1 + max(tree_height(node.left, nil), tree_height(node.right, nil))


if __name__ == "__main__":
    data = [77, 89, 74, 68, 70, 49, 5, 62, 51]

    bst = BST()
    rbt = RBTree()

    for val in data:
        bst.insert(val)
        rbt.insert(val)

    print("\nВисота BST:", tree_height(bst.root))
    print("Висота ЧЧД:", tree_height(rbt.root, rbt.NIL))
    print("Чорна висота ЧЧД:", rbt.black_height())

    bst_in, bst_stack = [], []
    inorder_with_stack(bst.root, [], bst_in, bst_stack)
    bst_pre, bst_post = [], []
    preorder(bst.root, bst_pre)
    postorder(bst.root, bst_post)

    rb_in, rb_stack = [], []
    inorder_with_stack(rbt.root, [], rb_in, rb_stack, rbt.NIL)
    rb_pre, rb_post = [], []
    preorder(rbt.root, rb_pre, rbt.NIL)
    postorder(rbt.root, rb_post, rbt.NIL)

    print("\nBST inorder:", bst_in)
    print("BST preorder:", bst_pre)
    print("BST postorder:", bst_post)
    print("BST макс. глибина стека:", max(len(s) for s in bst_stack))

    print("\nЧЧД inorder:", rb_in)
    print("ЧЧД preorder:", rb_pre)
    print("ЧЧД postorder:", rb_post)
    print("ЧЧД макс. глибина стека:", max(len(s) for s in rb_stack))

    print("\nВидалення з BST:")
    for key in [89, 74, 77]:
        bst.delete(key)
        res = []
        preorder(bst.root, res)
        print(f"Після видалення {key} (preorder): {res}")

    print("\nВидалення з ЧЧД:")
    for key in [74, 5, 68]:
        rbt.delete(key)
