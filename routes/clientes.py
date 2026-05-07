from flask import Blueprint, request, jsonify
from config import get_connection

clientes_bp = Blueprint('clientes', __name__)


# Crear cliente
@clientes_bp.route('/clientes', methods=['POST'])
def crear_cliente():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (razon_social, nombre_comercial, rfc, correo, telefono) "
        "VALUES (%s, %s, %s, %s, %s) RETURNING id",
        (data['razon_social'], data['nombre_comercial'], data['rfc'],
         data['correo'], data['telefono'])
    )
    id_nuevo = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Cliente creado", "id": id_nuevo}), 201


# Obtener todos los clientes
@clientes_bp.route('/clientes', methods=['GET'])
def obtener_clientes():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes")
    filas = cursor.fetchall()
    cursor.close()
    conn.close()
    clientes = []
    for fila in filas:
        clientes.append({
            "id": fila[0], "razon_social": fila[1], "nombre_comercial": fila[2],
            "rfc": fila[3], "correo": fila[4], "telefono": fila[5]
        })
    return jsonify(clientes), 200


# Obtener un cliente
@clientes_bp.route('/clientes/<int:id>', methods=['GET'])
def obtener_cliente(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE id = %s", (id,))
    fila = cursor.fetchone()
    cursor.close()
    conn.close()
    if not fila:
        return jsonify({"error": "Cliente no encontrado"}), 404
    return jsonify({
        "id": fila[0], "razon_social": fila[1], "nombre_comercial": fila[2],
        "rfc": fila[3], "correo": fila[4], "telefono": fila[5]
    }), 200


# Actualizar cliente
@clientes_bp.route('/clientes/<int:id>', methods=['PUT'])
def actualizar_cliente(id):
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE clientes SET razon_social=%s, nombre_comercial=%s, rfc=%s, "
        "correo=%s, telefono=%s WHERE id=%s",
        (data['razon_social'], data['nombre_comercial'], data['rfc'],
         data['correo'], data['telefono'], id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Cliente actualizado"}), 200


# Eliminar cliente
@clientes_bp.route('/clientes/<int:id>', methods=['DELETE'])
def eliminar_cliente(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Cliente eliminado"}), 200
