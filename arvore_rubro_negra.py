import networkx as nx
import matplotlib.pyplot as plt

RED = "RED"
BLACK = "BLACK"

class RBNode:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.left = None
        self.right = None
        self.parent = None

class RedBlackTree:
    def __init__(self):
        self.NIL = RBNode(None)
        self.NIL.color = BLACK
        self.root = self.NIL

    
    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y

        x.parent = y.parent
        if y.parent is None:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x

        x.right = y
        y.parent = x

    
    def insert(self, key):
        new_node = RBNode(key)
        new_node.left = self.NIL
        new_node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            if new_node.key < current.key:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif new_node.key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        new_node.color = RED
        self.fix_insert(new_node)

    def fix_insert(self, z):
        while z.parent and z.parent.color == RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y and y.color == RED:
                    z.parent.color = BLACK
                    y.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y and y.color == RED:
                    z.parent.color = BLACK
                    y.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.left_rotate(z.parent.parent)
        self.root.color = BLACK

    
    def plot(self, filename="red_black"):
        G = nx.DiGraph()
        pos = {}

        def traverse(node, x=0, y=0, dx=1):
            if node == self.NIL:
                return

            label = f"{node.key}\n({node.color})"
            G.add_node(label)
            pos[label] = (x, y)

            if node.left != self.NIL:
                left_label = f"{node.left.key}\n({node.left.color})"
                G.add_edge(label, left_label)
                traverse(node.left, x - dx, y - 1, dx / 2)

            if node.right != self.NIL:
                right_label = f"{node.right.key}\n({node.right.color})"
                G.add_edge(label, right_label)
                traverse(node.right, x + dx, y - 1, dx / 2)

        traverse(self.root)

        plt.figure(figsize=(10, 7))
        nx.draw(G, pos, with_labels=True, node_size=900)
        plt.title("Árvore Rubro-Negra")
        plt.savefig(filename + ".png")
        plt.show()
