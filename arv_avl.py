import time
import random
import sys
from collections import deque
import numpy as np
import matplotlib.pyplot as plt

#Credits --> "https://www.geeksforgeeks.org/insertion-in-an-avl-tree/"

sys.setrecursionlimit(10**6)

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key 
        self.height = 1  

class AVLTree:
    def __init__(self):
        self.root = None
        self.rotation_count = 0  

    def height(self, node):
        if node:
            return node.height  
        else:
            return 0

    def balance_factor(self, node):
        if node:
            return self.height(node.left) - self.height(node.right)  
        else:
            return 0

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def rotate_right(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self.update_height(y)
        self.update_height(x)
        self.rotation_count += 1  
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self.update_height(x)
        self.update_height(y)
        self.rotation_count += 1 
        return y

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        
        if key == node.key:  
            return node

        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)

        self.update_height(node)

        balance = self.balance_factor(node)

        # Esquerda --> Esquerda
        if balance > 1 and key < node.left.key:
            return self.rotate_right(node)

        # Direita --> Direita
        if balance < -1 and key > node.right.key:
            return self.rotate_left(node)

        # Esquerda --> Direita
        if balance > 1 and key > node.left.key:
            node.left = self.rotate_left(node.left)
            self.rotation_count += 1  
            return self.rotate_right(node)

        # Direita --> Esquerda
        if balance < -1 and key < node.right.key:
            node.right = self.rotate_right(node.right)
            self.rotation_count += 1  
            return self.rotate_left(node)

        return node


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
    tree = AVLTree()
    start_time = time.time()
    
    for key in data:
        tree.insert(key)
    
    end_time = time.time()
    return end_time - start_time,tree.rotation_count, tree  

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

plt.title("Regressão Logarítmica do Tempo de Inserção Árvore AVL")
plt.xlabel("Tamanho da Lista (n)")
plt.ylabel("Tempo de Execução (segundos)")
plt.ylim(0)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()