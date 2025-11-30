import networkx as nx
import matplotlib.pyplot as plt

class KDNode:
    def __init__(self, point):
        self.point = point
        self.left = None
        self.right = None
        self.count = 1

class KDTree2D:
    def __init__(self):
        self.root = None

    def insert(self, point):
        self.root = self._insert(self.root, point, depth=0)

    def _insert(self, node, point, depth):
        if node is None:
            return KDNode(point)

        if node.point == point:
            node.count += 1
            return node

        axis = depth % 2
        if point[axis] < node.point[axis]:
            node.left = self._insert(node.left, point, depth + 1)
        else:
            node.right = self._insert(node.right, point, depth + 1)

        return node

    def search(self, point):
        return self._search(self.root, point, depth=0)

    def _search(self, node, point, depth):
        if node is None:
            return False
        if node.point == point:
            return True

        axis = depth % 2
        if point[axis] < node.point[axis]:
            return self._search(node.left, point, depth + 1)
        else:
            return self._search(node.right, point, depth + 1)

  
    def plot(self, filename="kd_tree"):
        G = nx.DiGraph()
        pos = {}

        def traverse(node, x=0, y=0, dx=1):
            if not node:
                return
            label = f"{node.point}"
            G.add_node(label)
            pos[label] = (x, y)

            if node.left:
                left_label = f"{node.left.point}"
                G.add_edge(label, left_label)
                traverse(node.left, x - dx, y - 1, dx / 2)

            if node.right:
                right_label = f"{node.right.point}"
                G.add_edge(label, right_label)
                traverse(node.right, x + dx, y - 1, dx / 2)

        traverse(self.root)

        plt.figure(figsize=(8, 6))
        nx.draw(G, pos, with_labels=True, node_size=800, node_color="#91c2ff")
        plt.title("KD-Tree")
        plt.savefig(filename + ".png")
        plt.show()
