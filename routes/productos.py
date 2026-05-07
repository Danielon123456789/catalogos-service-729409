from flask import Blueprint, request, jsonify
from config import get_connection

productos_bp = Blueprint('productos', __name__)


# Crear producto
@productos_bp.route('/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO productos (nombre, unidad_medida, precio_base) "
        "VALUES (%s, %s, %s) RETURNING id",
        (data['nombre'], data['unidad_medida'], data['precio_base'])
    )
    id_nuevo = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Producto creado", "id": id_nuevo}), 201


# Obtener todos los productos
@productos_bp.route('/productos', methods=['GET'])
def obtener_productos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    filas = cursor.fetchall()
    cursor.close()
    conn.close()
    productos = []
    for fila in filas:
        productos.append({
            "id": fila[0], "nombre": fila[1],
            "unidad_medida": fila[2], "precio_base": float(fila[3])
        })
    return jsonify(productos), 200


# Obtener un producto
@productos_bp.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = %s", (id,))
    fila = cursor.fetchone()
    cursor.close()
    conn.close()
    if not fila:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({
        "id": fila[0], "nombre": fila[1],
        "unidad_medida": fila[2], "precio_base": float(fila[3])
    }), 200


# Actualizar producto
@productos_bp.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE productos SET nombre=%s, unidad_medida=%s, precio_base=%s WHERE id=%s",
        (data['nombre'], data['unidad_medida'], data['precio_base'], id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Producto actualizado"}), 200


# Eliminar producto
@productos_bp.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Producto eliminado"}), 200
