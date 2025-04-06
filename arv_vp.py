import time
import random
import sys
from collections import deque
import numpy as np
import matplotlib.pyplot as plt

#Credits --> "https://www.geeksforgeeks.org/insertion-in-red-black-tree/"

sys.setrecursionlimit(10**6)

VERMELHO = True
PRETO = False

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key 
        self.color = VERMELHO  
        self.parent = None  

class RedBlackTree:
    def __init__(self):
        self.root = None
        self.rotation_count = 0  

    def is_red(self, node):
        return node.color if node else PRETO

    def rotate_left(self, node):
        x = node.right
        node.right = x.left
        if x.left:
            x.left.parent = node
        x.parent = node.parent
        if not node.parent:
            self.root = x
        elif node == node.parent.left:
            node.parent.left = x
        else:
            node.parent.right = x
        x.left = node
        node.parent = x
        self.rotation_count += 1  
        return x

    def rotate_right(self, node):
        x = node.left
        node.left = x.right
        if x.right:
            x.right.parent = node
        x.parent = node.parent
        if not node.parent:
            self.root = x
        elif node == node.parent.right:
            node.parent.right = x
        else:
            node.parent.left = x
        x.right = node
        node.parent = x
        self.rotation_count += 1  
        return x

    def fix_insert(self, node):
        while node != self.root and self.is_red(node.parent):
            if node.parent == node.parent.parent.left:
                tio = node.parent.parent.right
                if self.is_red(tio):
                    node.parent.color = PRETO
                    tio.color = PRETO
                    node.parent.parent.color = VERMELHO
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self.rotate_left(node)
                    node.parent.color = PRETO
                    node.parent.parent.color = VERMELHO
                    self.rotate_right(node.parent.parent)
            else:
                tio = node.parent.parent.left
                if self.is_red(tio):
                    node.parent.color = PRETO
                    tio.color = PRETO
                    node.parent.parent.color = VERMELHO
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self.rotate_right(node)
                    node.parent.color = PRETO
                    node.parent.parent.color = VERMELHO
                    self.rotate_left(node.parent.parent)
        self.root.color = PRETO

    def insert(self, key):
        if not self.root:
            self.root = Node(key)
            self.root.color = PRETO
            return
        
        # Inserção recursiva
        self.root = self._insert(self.root, key)
        novo_no = self.find_node(self.root, key)
        self.fix_insert(novo_no)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        
        if key == node.key:  
            return node
        
        if key < node.key:
            node.left = self._insert(node.left, key)
            node.left.parent = node
        else:
            node.right = self._insert(node.right, key)
            node.right.parent = node
        
        return node


    def find_node(self, node, key):
        if node is None:
            return None
        if key == node.key:  
            return node
        if key < node.key:
            return self.find_node(node.left, key)
        return self.find_node(node.right, key)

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
    tree = RedBlackTree()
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

plt.title("Regressão Logarítmica do Tempo de Inserção em Árvore VP")
plt.xlabel("Tamanho da Lista (n)")
plt.ylabel("Tempo de Execução (segundos)")
plt.ylim(0)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()