# =========================================
# Implementación de Árbol General (n-ario)
# =========================================

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.hijos = []

# ========================
# 1. Recorrido Preorden
# ========================
def preorden(n):
    if n:
        print(n.dato, end=" ")
        for h in n.hijos:
            preorden(h)

# ========================
# 2. Contar nodos
# ========================
def contar_nodos(n):
    if not n:
        return 0
    cant = 1
    for h in n.hijos:
        cant += contar_nodos(h)
    return cant

# ========================
# 3. Altura del árbol
# ========================
def altura(n):
    if not n:
        return 0
    if not n.hijos:
        return 1
    return 1 + max(altura(h) for h in n.hijos)

# ========================
# 4. Contar nodos en un nivel
# ========================
def contar_nodos_nivel(nivel, raiz, actual=1):
    if not raiz:
        return 0
    if nivel == actual:
        return 1
    cant = 0
    for x in raiz.hijos:
        cant += contar_nodos_nivel(nivel, x, actual+1)
    return cant

# ========================
# 5. Contar nodos con más de N hijos
# ========================
def cont_hijos(raiz, n):
    if not raiz:
        return 0
    if len(raiz.hijos) > n:
        cant = 1
    else:
        cant = 0
    for x in raiz.hijos:
        cant += cont_hijos(x, n)
    return cant

# ========================
# 6. Buscar un valor en el árbol
# ========================
def buscar(raiz, valor):
    if not raiz:
        return False
    if raiz.dato == valor:
        return True
    for h in raiz.hijos:
        if buscar(h, valor):
            return True
    return False

# ========================
# 7. Contar hojas
# ========================
def contar_hojas(raiz):
    if not raiz:
        return 0
    if not raiz.hijos:
        return 1
    cant = 0
    for h in raiz.hijos:
        cant += contar_hojas(h)
    return cant

# ========================
# 8. Nivel de un nodo
# ========================
def nivel_nodo(raiz, valor, nivel=1):
    if not raiz:
        return -1
    if raiz.dato == valor:
        return nivel
    for x in raiz.hijos:
        nivel_hijo = nivel_nodo(x, valor, nivel+1)
        if nivel_hijo != -1:
            return nivel_hijo
    return -1



# 9. Contar hojas en un subárbol dado
def hojas_subarbol(raiz, valor):
    if not raiz:
        return 0
    if raiz.dato == valor:
        return contar_hojas(raiz)
    for x in raiz.hijos:
        hojas = hojas_subarbol(x, valor)
        if hojas > 0:
            return hojas
    return 0


# 10. Comparar dos árboles
def comparar_arboles(r1, r2):
    if not r1 and not r2:
        return True
    if not r1 or not r2:
        return False
    if r1.dato != r2.dato:
        return False
    if len(r1.hijos) != len(r2.hijos):
        return False
    for i in range(len(r1.hijos)):
        if not comparar_arboles(r1.hijos[i], r2.hijos[i]):
            return False
    return True


# 11. Recorrido en preorden
def preorden(raiz):
    if not raiz:
        return []
    nodos = [raiz.dato]
    for x in raiz.hijos:
        nodos.extend(preorden(x))
    return nodos






# =========================================
# Construcción del árbol de ejemplo
# =========================================
#       A
#     / | \ \
#    B  C  D  E
#   / \      / \
#  F   G    H   I

A = Nodo("A")
B = Nodo("B")
C = Nodo("C")
D = Nodo("D")
E = Nodo("E")
F = Nodo("F")
G = Nodo("G")
H = Nodo("H")
I = Nodo("I")

A.hijos = [B, C, D, E]
B.hijos = [F, G]
E.hijos = [H, I]

# =========================================
# Pruebas
# =========================================
print("Preorden:")
preorden(A)  # A B F G C D E H I
print("\nTotal de nodos:", contar_nodos(A))
print("Altura del árbol:", altura(A))
print("Nodos en nivel 3:", contar_nodos_nivel(3, A))
print("Nodos con más de 1 hijo:", cont_hijos(A, 1))
print("Buscar 'H':", buscar(A, "H"))
print("Buscar 'Z':", buscar(A, "Z"))
print("Cantidad de hojas:", contar_hojas(A))
print("Nivel del nodo 'E':", nivel_nodo(A, "E"))
print("Nivel del nodo 'I':", nivel_nodo(A, "I"))
