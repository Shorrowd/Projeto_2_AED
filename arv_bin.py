import time
import random
import sys
from collections import deque
import numpy as np
import matplotlib.pyplot as plt

#Credits --> "https://www.geeksforgeeks.org/introduction-to-binary-tree/"

sys.setrecursionlimit(10**6)

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key  

class BinaryTree:
    def __init__(self):
        self.root = None

    def find(self, key):
        if not self.root:
            return None

        queue = deque([self.root])
        while queue:
            current = queue.popleft()
            if current.key == key:
                return current
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        return None

    def insert(self, key):
        if not self.root:
            self.root = Node(key)
            return

        if self.find(key):
            return  

        queue = deque([self.root])
        while queue:
            current = queue.popleft()

            if not current.left:
                current.left = Node(key)
                return
            else:
                queue.append(current.left)

            if not current.right:
                current.right = Node(key)
                return
            else:
                queue.append(current.right)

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
    tree = BinaryTree()
    start_time = time.time()
    
    for key in data:
        tree.insert(key)
    
    end_time = time.time()
    return end_time - start_time, tree  

tamanhos = [1000, 500, 7500, 20000]
tempos = {"A": [], "B": [], "C": [], "D": []}

for tamanho in tamanhos:
    A, B, C, D = gerar_listas(tamanho)
    for nome, conjunto in [("A", A), ("B", B), ("C", C), ("D", D)]:
        tempo, bt = medir_tempo_insercao(conjunto)
        tempos[nome].append(tempo)
    
        print(f"\nConjunto {nome}:")
        print(f"Tempo de inserção: {round(tempo, 3)} segundos\n")
        #bt.print_tree()

for nome in ["A", "B", "C", "D"]:
    x = np.array(tamanhos)
    y = np.array(tempos[nome])
    
    # Regressão linear simples
    coeffs = np.polyfit(x, y, 1)  
    fit_fn = np.poly1d(coeffs)

    plt.plot(x, y, "o", label=f"Dados {nome}")
    plt.plot(x, fit_fn(x), "--", label=f"Ajuste {nome}")

plt.title("Regressão Linear do Tempo de Inserção em Árvore Binária")
plt.xlabel("Tamanho da Lista (n)")
plt.ylabel("Tempo de Execução (segundos)")
plt.ylim(0)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()