import unittest
from busqueda_binaria import busqueda_binaria


class TestBusquedaBinaria(unittest.TestCase):

    def setUp(self):
        self.datos = [5, 12, 18, 27, 33, 41, 56, 70, 88]  # ejemplo de la clase

    def test_objetivo_de_la_clase(self):
        pos, _ = busqueda_binaria(self.datos, 41)
        self.assertEqual(pos, 5)

    def test_coleccion_vacia(self):
        self.assertEqual(busqueda_binaria([], 10), (-1, 0))

    def test_un_solo_elemento_encontrado(self):
        self.assertEqual(busqueda_binaria([7], 7), (0, 1))

    def test_un_solo_elemento_no_encontrado(self):
        pos, _ = busqueda_binaria([7], 3)
        self.assertEqual(pos, -1)

    def test_primer_elemento(self):
        pos, _ = busqueda_binaria(self.datos, 5)
        self.assertEqual(pos, 0)

    def test_ultimo_elemento(self):
        pos, _ = busqueda_binaria(self.datos, 88)
        self.assertEqual(pos, len(self.datos) - 1)

    def test_objetivo_inexistente_en_medio(self):
        pos, _ = busqueda_binaria(self.datos, 30)
        self.assertEqual(pos, -1)

    def test_objetivo_menor_que_todos(self):
        pos, _ = busqueda_binaria(self.datos, 1)
        self.assertEqual(pos, -1)

    def test_objetivo_mayor_que_todos(self):
        pos, _ = busqueda_binaria(self.datos, 999)
        self.assertEqual(pos, -1)

    def test_duplicados_devuelve_una_posicion_valida(self):
        datos = [1, 3, 3, 3, 3, 9]
        pos, _ = busqueda_binaria(datos, 3)
        self.assertEqual(datos[pos], 3)

    def test_comparaciones_no_superan_log2_n(self):
        # Para n = 10 el máximo teórico es 4 comparaciones
        datos = list(range(10))
        for objetivo in list(range(10)) + [-5, 50]:
            _, comps = busqueda_binaria(datos, objetivo)
            self.assertLessEqual(comps, 4)


if __name__ == "__main__":
    unittest.main()