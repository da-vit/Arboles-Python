# ==============================================
# UNIVERSIDAD SAN ANTONIO ABAD DEL CUSCO
# Departamento Académico de Informática
# Algoritmo y Estructura de Datos II
#
# Clase ABB con: insertar, recorrer, buscar, eliminar
# ==============================================

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izq = None
        self.der = None


class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

    # -------------------------
    # Insertar
    # -------------------------
    def insertar(self, dato):
        if self.raiz is None:
            self.raiz = Nodo(dato)
        else:
            self.insertar_rec(self.raiz, dato)

    def insertar_rec(self, nodo, dato):
        if dato < nodo.dato:
            if nodo.izq is None:
                nodo.izq = Nodo(dato)
            else:
                self.insertar_rec(nodo.izq, dato)
        else:
            if nodo.der is None:
                nodo.der = Nodo(dato)
            else:
                self.insertar_rec(nodo.der, dato)

    # -------------------------
    # Recorridos
    # -------------------------
    def inorden(self, nodo):
        if nodo:
            self.inorden(nodo.izq)
            print(nodo.dato, end=" ")
            self.inorden(nodo.der)

    def preorden(self, nodo):
        if nodo:
            print(nodo.dato, end=" ")
            self.preorden(nodo.izq)
            self.preorden(nodo.der)

    def postorden(self, nodo):
        if nodo:
            self.postorden(nodo.izq)
            self.postorden(nodo.der)
            print(nodo.dato, end=" ")

    # -------------------------
    # Búsqueda
    # -------------------------
    def buscar(self, nodo, dato):
        if nodo is None:
            return False
        if dato == nodo.dato:
            return True
        elif dato < nodo.dato:
            return self.buscar(nodo.izq, dato)
        else:
            return self.buscar(nodo.der, dato)

    # -------------------------
    # Eliminación
    # -------------------------
    def eliminar(self, nodo, dato):
        if nodo is None:
            return nodo

        if dato < nodo.dato:
            nodo.izq = self.eliminar(nodo.izq, dato)
        elif dato > nodo.dato:
            nodo.der = self.eliminar(nodo.der, dato)
        else:
            # Caso 1: sin hijos
            if nodo.izq is None and nodo.der is None:
                return None
            # Caso 2: un hijo
            elif nodo.izq is None:
                return nodo.der
            elif nodo.der is None:
                return nodo.izq
            # Caso 3: dos hijos
            else:
                sucesor = self.minimo(nodo.der)
                nodo.dato = sucesor.dato
                nodo.der = self.eliminar(nodo.der, sucesor.dato)

        return nodo

    def minimo(self, nodo):
        actual = nodo
        while actual.izq is not None:
            actual = actual.izq
        return actual


# ==============================================
# Construcción del ABB con los datos del gráfico
# ==============================================
abb = ArbolBinarioBusqueda()
datos = [15, 9, 20, 6, 14, 17, 64, 13, 24, 72]

for d in datos:
    abb.insertar(d)

# ==============================================
# Pruebas de recorridos
# ==============================================
print("Recorrido Inorden: ", end="")
abb.inorden(abb.raiz)
print("\nRecorrido Preorden: ", end="")
abb.preorden(abb.raiz)
print("\nRecorrido Postorden: ", end="")
abb.postorden(abb.raiz)

# Buscar algunos valores
print("\n\nBuscar 24:", abb.buscar(abb.raiz, 24))
print("Buscar 10:", abb.buscar(abb.raiz, 10))

# ----------------------------
# Eliminaciones en los 3 casos
# ----------------------------

# Caso 1: Nodo sin hijos (hoja) -> eliminar 13
print("\nEliminar 13 (nodo hoja)...")
abb.raiz = abb.eliminar(abb.raiz, 13)
print("Recorrido Inorden después de eliminar 13: ", end="")
abb.inorden(abb.raiz)

# Caso 2: Nodo con un hijo -> eliminar 14
print("\n\nEliminar 14 (nodo con un hijo)...")
abb.raiz = abb.eliminar(abb.raiz, 14)
print("Recorrido Inorden después de eliminar 14: ", end="")
abb.inorden(abb.raiz)

# Caso 3: Nodo con dos hijos -> eliminar 20
print("\n\nEliminar 20 (nodo con dos hijos)...")
abb.raiz = abb.eliminar(abb.raiz, 20)
print("Recorrido Inorden después de eliminar 20: ", end="")
abb.inorden(abb.raiz)


# ==============================================
# PROBLEMAS PROPUESTOS PARA PRACTICAR
# ==============================================
# 1) Insertar los números [5, 7, 30, 80] al ABB y mostrar
#    nuevamente el recorrido inorden.
#
# 2) Implementar una función que calcule la altura del ABB.
#
# 3) Implementar una función que cuente el número de hojas (nodos sin hijos).
#
# 4) Implementar una función que muestre el valor mínimo y máximo del ABB.
#
# 5) Buscar los valores 64, 100 y 6 en el ABB e imprimir el resultado.
#
# 6) Eliminar el nodo raíz actual (15) y mostrar cómo cambia el árbol.
#
# 7) Implementar un método que cuente el número total de nodos en el árbol.
#
# 8) Verificar si un valor pertenece al ABB antes de eliminarlo (si no existe,
#    mostrar un mensaje que diga "No se puede eliminar, no existe en el árbol").
#
# 9) Implementar un recorrido por niveles (BFS) del árbol.
#
# 10) Dibujar el árbol resultante en papel después de realizar
#     todas las operaciones de inserción y eliminación.

