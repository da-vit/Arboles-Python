# ============================================================
# 2.1 ACTIVIDAD 1: Implementación del árbol AVL
# ============================================================

class Nodo:  # Clase para representar un nodo del AVL
    def __init__(self, key):  # Constructor del nodo
        self.key = key  # Valor que guarda el nodo
        self.izq = None  # Hijo izquierdo
        self.der = None  # Hijo derecho
        self.h = 1  # Altura del nodo


class ArbolAVL:  # Clase principal del árbol AVL
    def __init__(self):  # Constructor
        self.root = None  # La raíz inicia vacía

    def _altura(self, n):  # Devuelve la altura de un nodo
        if n is None:
            return 0  # Si no existe, altura=0
        return n.h  # Si existe, se devuelve su altura

    def _actualizar_altura(self, n):  # Recalcula la altura
        # Altura = 1+max(izq,der)
        n.h = 1 + max(self._altura(n.izq), self._altura(n.der))

    def _FE(self, n):  # Calcula el factor de equilibrio
        if n is None:
            return 0  # Si no hay nodo, FE=0
        # FE = alt(der)-alt(izq)
        return self._altura(n.der) - self._altura(n.izq)

    def _rotacion_derecha(self, y):  # Rotación simple derecha
        x = y.izq  # x = hijo izquierdo
        T2 = x.der  # T2 = subárbol derecho de x
        x.der = y  # y pasa a hijo derecho de x
        y.izq = T2  # T2 pasa a hijo izquierdo de y
        self._actualizar_altura(y)  # Actualizar altura y
        self._actualizar_altura(x)  # Actualizar altura x
        return x  # Nueva raíz es x

    def _rotacion_izquierda(self, x):  # Rotación simple izquierda
        y = x.der  # y = hijo derecho
        T2 = y.izq  # T2 = subárbol izquierdo de y
        y.izq = x  # x pasa a hijo izq de y
        x.der = T2  # T2 pasa a hijo der de x
        self._actualizar_altura(x)  # Actualizar altura x
        self._actualizar_altura(y)  # Actualizar altura y
        return y  # Nueva raíz es y

    def insertar(self, key):  # Método público de inserción
        self.root = self._insertar(self.root, key)  # Inserta recursivamente

    def _insertar(self, n, key):  # Inserta en subárbol
        if n is None:
            return Nodo(key)  # Si está vacío, crear nodo
        if key < n.key:
            n.izq = self._insertar(n.izq, key)  # Ir a la izquierda
        elif key > n.key:
            n.der = self._insertar(n.der, key)  # Ir a la derecha
        else:
            return n  # Clave repetida, no inserta
        self._actualizar_altura(n)  # Actualizar altura
        return self._balancear(n)  # Balancear y devolver

    def eliminar(self, key):  # Método público de eliminación
        self.root = self._eliminar(self.root, key)  # Eliminar desde raíz

    def _eliminar(self, n, key):  # Elimina en subárbol
        if n is None:
            return None  # Si vacío, nada que hacer
        if key < n.key:
            n.izq = self._eliminar(n.izq, key)  # Buscar en izq
        elif key > n.key:
            n.der = self._eliminar(n.der, key)  # Buscar en der
        else:  # Nodo encontrado
            if n.izq is None:
                return n.der  # Caso: solo hijo derecho
            if n.der is None:
                return n.izq  # Caso: solo hijo izquierdo
            suc = self._minimo(n.der)  # Buscar sucesor
            n.key = suc.key  # Reemplazar clave
            n.der = self._eliminar(n.der, suc.key)  # Eliminar sucesor
        self._actualizar_altura(n)  # Actualizar altura
        return self._balancear(n)  # Balancear y devolver

    def _minimo(self, n):  # Devuelve nodo mínimo
        while n.izq:
            n = n.izq  # Bajar siempre a la izquierda
        return n  # Retorna el más a la izq

    def _balancear(self, n):  # Balanceo según FE
        balance = self._FE(n)  # Calcular FE
        # Caso LL
        if balance < -1 and self._FE(n.izq) <= 0:
            return self._rotacion_derecha(n)
        # Caso LR
        if balance < -1 and self._FE(n.izq) > 0:
            n.izq = self._rotacion_izquierda(n.izq)  # Rot izq en hijo
            return self._rotacion_derecha(n)  # Rot der en n
        # Caso RR
        if balance > 1 and self._FE(n.der) >= 0:
            return self._rotacion_izquierda(n)
        # Caso RL
        if balance > 1 and self._FE(n.der) < 0:
            n.der = self._rotacion_derecha(n.der)  # Rot der en hijo
            return self._rotacion_izquierda(n)  # Rot izq en n
        return n  # Si balanceado, devolver igual

    def inorden(self):  # Recorrido inorden público
        res = []  # Lista resultado
        self._inorden(self.root, res)  # Llamada recursiva
        return res  # Devolver recorrido

    def _inorden(self, n, out):  # Recorrido inorden recursivo
        if n:  # Si nodo existe
            self._inorden(n.izq, out)  # Recorrer izquierda
            out.append(n.key)  # Visitar nodo
            self._inorden(n.der, out)  # Recorrer derecha

# ============================================================
# 2.2 ACTIVIDAD 2: Búsqueda
# ============================================================

    def buscar(self, key):  # Busca una clave en el árbol
        n = self.root  # Empezar desde la raíz
        while n:  # Mientras haya nodos
            if key == n.key:
                return True  # Si coincide, encontrado
            if key < n.key:
                n = n.izq  # Si es menor, ir a la izquierda
            else:
                n = n.der  # Si es mayor, ir a la derecha
        return False  # Si termina el bucle, no está

# ============================================================
# 2.3 ACTIVIDAD 3: Recorridos preorden y postorden
# ============================================================

    def preorden(self):
        res = []
        self._preorden(self.root, res)
        return res

    def _preorden(self, n, out):
        if n:
            out.append(n.key)  # Visitar nodo primero
            self._preorden(n.izq, out)
            self._preorden(n.der, out)

    def postorden(self):
        res = []
        self._postorden(self.root, res)
        return res

    def _postorden(self, n, out):
        if n:
            self._postorden(n.izq, out)
            self._postorden(n.der, out)
            out.append(n.key)  # Visitar nodo al final

# ============================================================
# 2.4 ACTIVIDAD 4: Contar nodos
# ============================================================

    def contar_nodos(self):
        return self._contar_nodos(self.root)

    def _contar_nodos(self, n):
        if n is None:
            return 0
        return 1 + self._contar_nodos(n.izq) + self._contar_nodos(n.der)


# ============================================================
# FUNCIÓN PRINCIPAL DE PRUEBA
# ============================================================

def main():
    avl = ArbolAVL()  # Crear árbol vacío
    datos = [10, 20, 30, 40, 50, 25, 35]  # Datos de ejemplo
    for x in datos:
        avl.insertar(x)  # Insertar cada dato

    print("Árbol creado con:", datos)
    print("INORDEN:", avl.inorden())

    # ACTIVIDAD 3: Mostrar preorden y postorden
    print("PREORDEN:", avl.preorden())
    print("POSTORDEN:", avl.postorden())

    # ACTIVIDAD 4: Contar nodos
    print("Total de nodos:", avl.contar_nodos())

    print("\n=== Eliminaciones ===")
    for d in [40, 30, 50]:
        avl.eliminar(d)
        print(f"Eliminé {d} -> INORDEN:", avl.inorden())
    print("Total de nodos después de eliminar:", avl.contar_nodos())

    # ACTIVIDAD 2: Pruebas de búsqueda
    print("\n=== Búsquedas ===")
    for q in [25, 99]:
        if avl.buscar(q):
            print(f"La clave {q} está en el árbol")
        else:
            print(f"La clave {q} NO está en el árbol")


if __name__ == "__main__":
    main()
