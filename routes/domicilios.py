from flask import Blueprint, request, jsonify
from config import get_connection

domicilios_bp = Blueprint('domicilios', __name__)


# Crear domicilio
@domicilios_bp.route('/domicilios', methods=['POST'])
def crear_domicilio():
    data = request.get_json()
    if data['tipo'] not in ['FACTURACION', 'ENVIO']:
        return jsonify({"error": "Tipo debe ser FACTURACION o ENVIO"}), 400
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO domicilios (cliente_id, domicilio, colonia, municipio, estado, tipo) "
        "VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
        (data['cliente_id'], data['domicilio'], data['colonia'],
         data['municipio'], data['estado'], data['tipo'])
    )
    id_nuevo = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Domicilio creado", "id": id_nuevo}), 201


# Obtener domicilios de un cliente
@domicilios_bp.route('/clientes/<int:cliente_id>/domicilios', methods=['GET'])
def obtener_domicilios(cliente_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM domicilios WHERE cliente_id = %s", (cliente_id,))
    filas = cursor.fetchall()
    cursor.close()
    conn.close()
    domicilios = []
    for fila in filas:
        domicilios.append({
            "id": fila[0], "cliente_id": fila[1], "domicilio": fila[2],
            "colonia": fila[3], "municipio": fila[4], "estado": fila[5], "tipo": fila[6]
        })
    return jsonify(domicilios), 200


# Obtener un domicilio
@domicilios_bp.route('/domicilios/<int:id>', methods=['GET'])
def obtener_domicilio(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM domicilios WHERE id = %s", (id,))
    fila = cursor.fetchone()
    cursor.close()
    conn.close()
    if not fila:
        return jsonify({"error": "Domicilio no encontrado"}), 404
    return jsonify({
        "id": fila[0], "cliente_id": fila[1], "domicilio": fila[2],
        "colonia": fila[3], "municipio": fila[4], "estado": fila[5], "tipo": fila[6]
    }), 200


# Actualizar domicilio
@domicilios_bp.route('/domicilios/<int:id>', methods=['PUT'])
def actualizar_domicilio(id):
    data = request.get_json()
    if data['tipo'] not in ['FACTURACION', 'ENVIO']:
        return jsonify({"error": "Tipo debe ser FACTURACION o ENVIO"}), 400
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE domicilios SET domicilio=%s, colonia=%s, municipio=%s, estado=%s, tipo=%s "
        "WHERE id=%s",
        (data['domicilio'], data['colonia'], data['municipio'],
         data['estado'], data['tipo'], id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Domicilio actualizado"}), 200


# Eliminar domicilio
@domicilios_bp.route('/domicilios/<int:id>', methods=['DELETE'])
def eliminar_domicilio(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM domicilios WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "Domicilio eliminado"}), 200
