from custom_queue import LinkedQueue

class TreeNode:
    """Representasi simpul tunggal Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree dari nol."""

    def __init__(self, root_data=None):
        self.root = (
            TreeNode(root_data)
            if root_data is not None else None
        )

    # Menghitung tinggi pohon
    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # Menghitung jumlah seluruh node
    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    # Menghitung jumlah daun
    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # DFS PRE-ORDER (NODE - LEFT - RIGHT)

    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    # DFS IN-ORDER (LEFT - NODE - RIGHT)
 
    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result


    # DFS POST-ORDER (LEFT - RIGHT - NODE)

    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # BFS LEVEL ORDER

    def level_order_traversal(self):
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()

        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result

# REKONSTRUKSI BINARY TREE

def build_tree_from_traversal(preorder_list, inorder_list):
    """Membangun Binary Tree dari Pre-Order dan In-Order."""

    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root

# STUDI KASUS UKURAN DIREKTORI


def calculate_total_size(node):
    """Menghitung total ukuran direktori dengan Post-Order."""

    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    return node.data + left_size + right_size

if __name__ == "__main__":

    # Membuat pohon A sampai F
    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    tree.root.right.right = TreeNode('F')

    # Tugas 1: Properti pohon
    print("=== PROPERTI BINARY TREE ===")
    print("Tinggi pohon:",
          tree.get_height(tree.root))

    print("Jumlah node:",
          tree.count_nodes(tree.root))

    print("Jumlah daun:",
          tree.count_leaves(tree.root))

    # Tugas 2: DFS
    print("\n=== DFS TRAVERSAL ===")
    print("Pre-Order:",
          tree.preorder_traversal(tree.root))

    print("In-Order:",
          tree.inorder_traversal(tree.root))

    print("Post-Order:",
          tree.postorder_traversal(tree.root))

    # Tugas 3: BFS
    print("\n=== BFS TRAVERSAL ===")
    print("Level-Order:",
          tree.level_order_traversal())

    # Rekonstruksi pohon
    print("\n=== TREE RECONSTRUCTION ===")

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        pre_seq, in_seq
    )

    temp_tree = BinaryTree()
    temp_tree.root = reconstructed_root

    print("Hasil Post-Order Rekonstruksi:",
          temp_tree.postorder_traversal(
              temp_tree.root
          ))

    # Studi kasus ukuran direktori
    print("\n=== UKURAN DIREKTORI ===")

    root = TreeNode(0)
    root.left = TreeNode(0)
    root.right = TreeNode(0)

    root.left.left = TreeNode(2400)
    root.left.right = TreeNode(600)

    root.right.left = TreeNode(15000)

    print("Total ukuran direktori:",
          calculate_total_size(root), "KB")
