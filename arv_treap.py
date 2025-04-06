import time
import random
import sys
from collections import deque
import numpy as np
import matplotlib.pyplot as plt

#Credits --> "https://gist.github.com/irachex/3922705"

sys.setrecursionlimit(10**6)

class Node:
    def __init__(self, key):
        self.key = key
        self.priority = random.randint(0, 10**9)
        self.left = None
        self.right = None

class Treap:
    def __init__(self):
        self.root = None
        self.rotations = 0

    def rightRotate(self, parent_node):
        self.rotations += 1
        left_child = parent_node.left
        right_subtree_of_left = left_child.right

        # Realiza a rotação
        left_child.right = parent_node
        parent_node.left = right_subtree_of_left

        return left_child

    def leftRotate(self, parent_node):
        self.rotations += 1
        right_child = parent_node.right
        left_subtree_of_right = right_child.left

        # Realiza a rotação
        right_child.left = parent_node
        parent_node.right = left_subtree_of_right

        return right_child

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, current_node, key):
        if not current_node:
            return Node(key)

        if key == current_node.key:
            return current_node

        if key < current_node.key:
            current_node.left = self._insert(current_node.left, key)
            if current_node.left.priority > current_node.priority:
                current_node = self.rightRotate(current_node)
        else:
            current_node.right = self._insert(current_node.right, key)
            if current_node.right.priority > current_node.priority:
                current_node = self.leftRotate(current_node)

        return current_node

    def print_tree(self):
        if not self.root:
            print("Árvore vazia")
            return

        queue = deque([(self.root, 0)])
        current_level = 0
        level_nodes = []

        while queue:
            node, level = queue.popleft()

            if level > current_level:
                print(f"Level {current_level}: {' '.join(map(str, level_nodes))}")
                level_nodes = []
                current_level = level

            if node:
                level_nodes.append(node.key)
                if node.left:
                    queue.append((node.left, level + 1))
                if node.right:
                    queue.append((node.right, level + 1))

        if level_nodes:
            print(f"Level {current_level}: {' '.join(map(str, level_nodes))}")

def gerar_listas(tamanho):
    A = list(range(1, tamanho + 1))
    num_repetidos = int(tamanho * 0.05)
    indices = random.sample(range(1, tamanho), num_repetidos)
    for idx in indices:
        A[idx] = A[idx - 1]

    B = list(range(tamanho, 0, -1))
    indices = random.sample(range(1, tamanho), num_repetidos)
    for idx in indices:
        B[idx] = B[idx - 1]

    C = list(range(1, tamanho + 1))
    indices = random.sample(range(1, tamanho), num_repetidos)
    for idx in indices:
        C[idx] = C[idx - 1]
    random.shuffle(C)

    D = list(range(1, tamanho + 1))
    num_repetidos_D = int(tamanho * 0.9)
    indices = random.sample(range(1, tamanho), num_repetidos_D)
    for idx in indices:
        D[idx] = D[idx - 1]
    random.shuffle(D)

    return A, B, C, D

def medir_tempo_insercao(data):
    tree = Treap()
    start_time = time.time()
    
    for key in data:
        tree.insert(key)
    
    end_time = time.time()
    return end_time - start_time,tree.rotations, tree  

tamanhos = [100000, 200000, 300000, 400000, 500000, 600000, 700000, 800000, 900000, 1000000]
tempos = {"A": [], "B": [], "C": [], "D": []}

for tamanho in tamanhos:
    A, B, C, D = gerar_listas(tamanho)
    for nome, conjunto in [("A", A), ("B", B), ("C", C), ("D", D)]:
        tempo, rotacoes, bt = medir_tempo_insercao(conjunto)
        tempos[nome].append(tempo)
        
        print(f"\nConjunto {nome}:")
        print(f"Tempo de inserção: {round(tempo, 3)} segundos")
        print(f"Número de rotações: {rotacoes}\n")
        #bt.print_tree()

for nome in ["A", "B", "C", "D"]:
    x = np.array(tamanhos)
    y = np.array(tempos[nome])
    
    # Regressão logarítmica
    log_x = np.log2(x)
    coeffs = np.polyfit(log_x, y, 1)  
    fit_fn = np.poly1d(coeffs)

    plt.plot(x, y, "o", label=f"Dados {nome}")
    plt.plot(x, fit_fn(log_x), "--", label=f"Ajuste {nome}")

plt.title("Regressão Logarítmica do Tempo de Inserção em Árvore TREAP")
plt.xlabel("Tamanho da Lista (n)")
plt.ylabel("Tempo de Execução (segundos)")
plt.ylim(0)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()