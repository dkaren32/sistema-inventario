# Historial de versiones

## v1.0.0 (2026-11-30)
- Primera versión estable del Sistema de Inventario.
- Incorporación de la clase `Producto` y visualización de sus atributos (`src/producto.py`).
- Implementación de suite de pruebas automatizadas con `unittest` (`tests/test_producto.py`).
- Automatización de empaquetado y publicación mediante GitHub Actions.

## v1.0.1 (2026-11-30) - Versión rechazada
- Versión detenida automáticamente por el pipeline al detectarse un fallo en la visualización del precio durante las pruebas unitarias.

## v1.0.2 (2026-11-30)
- Corrección del formato de impresión del precio en el método `mostrar_informacion`.
- Validación satisfactoria de los 7 casos de prueba y publicación del paquete `sistema-inventario-v1.0.2.zip`.