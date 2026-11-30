import io
import sys
import unittest
from src.producto import Producto


class TestProducto(unittest.TestCase):
    def setUp(self):
        # Datos base establecidos en la tabla de casos de prueba (CP01 - CP06)
        self.producto1 = Producto("P001", "Teclado", 350, 10)

    def test_cp01_crear_producto(self):
        """CP01: Crear un producto con los datos proporcionados"""
        self.assertIsNotNone(self.producto1)
        self.assertEqual(self.producto1.codigo, "P001")
        self.assertEqual(self.producto1.nombre, "Teclado")
        self.assertEqual(self.producto1.precio, 350)
        self.assertEqual(self.producto1.existencia, 10)

    def test_cp02_mostrar_codigo(self):
        """CP02: Mostrar el código correctamente"""
        salida = io.StringIO()
        sys.stdout = salida
        self.producto1.mostrar_informacion()
        sys.stdout = sys.__stdout__
        self.assertIn("P001", salida.getvalue())

    def test_cp03_mostrar_nombre(self):
        """CP03: Mostrar el nombre correctamente"""
        salida = io.StringIO()
        sys.stdout = salida
        self.producto1.mostrar_informacion()
        sys.stdout = sys.__stdout__
        self.assertIn("Teclado", salida.getvalue())

    def test_cp04_mostrar_precio(self):
        """CP04: Mostrar el precio correctamente"""
        salida = io.StringIO()
        sys.stdout = salida
        self.producto1.mostrar_informacion()
        sys.stdout = sys.__stdout__
        self.assertIn("350", salida.getvalue())

    def test_cp05_mostrar_existencia(self):
        """CP05: Mostrar la existencia correctamente"""
        salida = io.StringIO()
        sys.stdout = salida
        self.producto1.mostrar_informacion()
        sys.stdout = sys.__stdout__
        self.assertIn("10", salida.getvalue())

    def test_cp06_mostrar_informacion_completa(self):
        """CP06: Mostrar los cuatro datos del producto"""
        salida = io.StringIO()
        sys.stdout = salida
        self.producto1.mostrar_informacion()
        sys.stdout = sys.__stdout__
        texto_mostrado = salida.getvalue()
        self.assertIn("P001", texto_mostrado)
        self.assertIn("Teclado", texto_mostrado)
        self.assertIn("350", texto_mostrado)
        self.assertIn("10", texto_mostrado)

    def test_cp07_crear_otro_producto(self):
        """CP07: Crear segundo producto sin confundir sus datos con el primero"""
        producto2 = Producto("P002", "Mouse", 180, 5)
        self.assertEqual(producto2.codigo, "P002")
        self.assertEqual(producto2.nombre, "Mouse")
        self.assertEqual(producto2.precio, 180)
        self.assertEqual(producto2.existencia, 5)
        # Verificar que el primer producto conserva sus propios datos
        self.assertEqual(self.producto1.codigo, "P001")
        self.assertEqual(self.producto1.nombre, "Teclado")


if __name__ == "__main__":
    unittest.main(verbosity=2)