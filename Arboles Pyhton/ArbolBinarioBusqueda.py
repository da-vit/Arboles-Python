class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None
        self.camino = []  # Para guardar el recorrido del último insertado

    # ---------- INSERCIÓN ----------
    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, nodo, valor):
        self.camino.append(nodo.valor)  # registrar el camino recorrido
        if valor < nodo.valor:
            if nodo.izq is None:
                nodo.izq = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.izq, valor)
        elif valor > nodo.valor:
            if nodo.der is None:
                nodo.der = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.der, valor)
        # Si el valor ya existe, no lo insertamos (opcional)

    # ---------- MOSTRAR COMO LISTA DE NODOS ----------
    def mostrar(self, nodo=None, nivel=0, lado="Raíz"):
        if nodo is None:
            nodo = self.raiz
        prefijo = "│   " * nivel
        print(f"{prefijo}{lado} → {nodo.valor}")
        if nodo.izq:
            self.mostrar(nodo.izq, nivel + 1, "Izq")
        if nodo.der:
            self.mostrar(nodo.der, nivel + 1, "Der")

    # ---------- MOSTRAR COMO ARBOL JERÁRQUICO ----------
    def mostrar_arbol(self, nodo=None, nivel=0, espacio=5):
        """Dibuja el árbol en texto con ramas jerárquicas."""
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            print("Árbol vacío")
            return

        if nodo.der:
            self.mostrar_arbol(nodo.der, nivel + 1, espacio)

        print(" " * (espacio * nivel) + f"→ {nodo.valor}")

        if nodo.izq:
            self.mostrar_arbol(nodo.izq, nivel + 1, espacio)


# ---------------- PROGRAMA PRINCIPAL ----------------
if __name__ == "__main__":
    abb = ArbolBinarioBusqueda()

    # Paso 1: Leer valores iniciales
    valores = input("Ingrese valores separados por comas: ")
    lista_valores = [int(x.strip()) for x in valores.split(",")]

    # Insertar valores iniciales
    for v in lista_valores:
        abb.insertar(v)

    print("\nÁrbol inicial (lista de nodos):")
    abb.mostrar()

    print("\nÁrbol inicial (estructura jerárquica):")
    abb.mostrar_arbol()

    # Paso 3: Insertar un nuevo valor
    nuevo = int(input("\nIngrese un nuevo valor para insertar: "))
    abb.camino = []  # limpiar antes de registrar el recorrido
    abb.insertar(nuevo)

    print("\nÁrbol después de insertar el nuevo valor (lista de nodos):")
    abb.mostrar()

    print("\nÁrbol después de insertar el nuevo valor (estructura jerárquica):")
    abb.mostrar_arbol()

    # Paso 5: Mostrar camino recorrido
    print("\nCamino seguido para insertar", nuevo, ":", " → ".join(map(str, abb.camino)), "→", nuevo)
