import numpy as np

# ==============================
# FUNCIONES
# ==============================

def es_simetrica(A):
    return np.array_equal(A, A.T)

def es_antisimetrica(A):
    return np.array_equal(A, -A.T)

def matriz_rotacion(theta):
    # Rotación en 2D
    return np.array([[np.cos(theta), -np.sin(theta)],
                     [np.sin(theta),  np.cos(theta)]])

# ==============================
# 1️⃣ MATRICES ROTACIONALES (3)
# ==============================

print("===== MATRICES ROTACIONALES =====")

# Ángulos en radianes
angulos = [np.pi/6, np.pi/4, np.pi/3]

for i, ang in enumerate(angulos):
    R = matriz_rotacion(ang)
    print(f"\nRotación {i+1} (θ = {ang} rad):")
    print(R)

# ==============================
# 2️⃣ MATRICES SIMÉTRICAS (3)
# ==============================

print("\n===== MATRICES SIMÉTRICAS =====")

S1 = np.array([[1,2,3],[2,5,6],[3,6,9]])
S2 = np.array([[4,0,1],[0,7,2],[1,2,3]])
S3 = np.array([[2,-1,0],[-1,3,5],[0,5,6]])

simetricas = [S1, S2, S3]

for i, M in enumerate(simetricas):
    print(f"\nMatriz {i+1}:")
    print(M)
    print("¿Es simétrica?", es_simetrica(M))

# ==============================
# 3️⃣ MATRICES ANTISIMÉTRICAS (3)
# ==============================

print("\n===== MATRICES ANTISIMÉTRICAS =====")

A1 = np.array([[0,2,-1],[-2,0,4],[1,-4,0]])
A2 = np.array([[0,5,3],[-5,0,2],[-3,-2,0]])
A3 = np.array([[0,-1,7],[1,0,-3],[-7,3,0]])

antisimetricas = [A1, A2, A3]

for i, M in enumerate(antisimetricas):
    print(f"\nMatriz {i+1}:")
    print(M)
    print("¿Es antisimétrica?", es_antisimetrica(M))
