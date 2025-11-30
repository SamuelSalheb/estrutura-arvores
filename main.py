from arvore_kd import KDTree2D
from arvore_rubro_negra import RedBlackTree
from arvore_234 import Tree234

print("\n===== 1) KD-TREE =====")
kd = KDTree2D()
points = [(7,2),(5,4),(9,6),(4,7),(8,1),(2,3),(5,4)]
for p in points:
    kd.insert(p)

print("Buscar (5,4):", kd.search((5,4)))
kd.plot("kd_plot")

print("\n===== 2) RED-BLACK TREE =====")
rb = RedBlackTree()
values = [20,15,25,10,18,22,30,5,12,17,19,21,23,28,35,
          3,7,11,13,16,27,29,32,40]

for v in values:
    rb.insert(v)

rb.plot("rbt_plot")

print("\n===== 3) ÁRVORE 2-3-4 =====")
t234 = Tree234()
for v in values:
    t234.insert(v)

t234.plot("arvore234_plot")
