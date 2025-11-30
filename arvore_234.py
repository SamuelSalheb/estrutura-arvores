import networkx as nx
import matplotlib.pyplot as plt

class Node234:
    def __init__(self):
        self.keys = []
        self.children = []
        self.leaf = True

    def is_full(self):
        return len(self.keys) == 3

class Tree234:
    def __init__(self):
        self.root = Node234()

    def search(self, key, node=None):
        if node is None:
            node = self.root

        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if i < len(node.keys) and key == node.keys[i]:
            return True

        if node.leaf:
            return False
        return self.search(key, node.children[i])

    def insert(self, key):
        r = self.root
        if r.is_full():
            s = Node234()
            s.leaf = False
            s.children.append(r)
            self.root = s
            self._split_child(s, 0)
            self._insert_nonfull(s, key)
        else:
            self._insert_nonfull(r, key)

    def _split_child(self, parent, i):
        full = parent.children[i]

        mid = full.keys[1]

        left = Node234()
        right = Node234()

        left.keys = [full.keys[0]]
        right.keys = [full.keys[2]]

        if not full.leaf:
            left.leaf = False
            right.leaf = False
            left.children = full.children[:2]
            right.children = full.children[2:]

        parent.keys.insert(i, mid)
        parent.children[i] = left
        parent.children.insert(i + 1, right)

    def _insert_nonfull(self, node, key):
        if node.leaf:
            node.keys.append(key)
            node.keys.sort()
        else:
            i = len(node.keys) - 1
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            if node.children[i].is_full():
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1

            self._insert_nonfull(node.children[i], key)

   
    def plot(self, filename="tree_234"):
        G = nx.DiGraph()
        pos = {}

        def traverse(node, x=0, y=0, dx=1):
            label = str(node.keys)
            G.add_node(label)
            pos[label] = (x, y)

            for idx, child in enumerate(node.children):
                child_label = str(child.keys)
                G.add_edge(label, child_label)
                traverse(child, x + (idx - len(node.children)/2) * dx, y - 1, dx / 2)

        traverse(self.root)

        plt.figure(figsize=(10, 7))
        nx.draw(G, pos, with_labels=True, node_size=1500, node_color="#ffdd91")
        plt.title("Árvore 2-3-4")
        plt.savefig(filename + ".png")
        plt.show()
