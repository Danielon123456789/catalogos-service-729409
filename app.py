from flask import Flask, jsonify
from routes.clientes import clientes_bp
from routes.domicilios import domicilios_bp
from routes.productos import productos_bp
from config import APP_PORT, ENVIRONMENT

app = Flask(__name__)

app.register_blueprint(clientes_bp)
app.register_blueprint(domicilios_bp)
app.register_blueprint(productos_bp)


@app.route('/health', methods=['GET'])
def health():
    """Health check para monitoreo y orquestadores."""
    return jsonify({
        "status": "ok",
        "service": "catalogos-service",
        "environment": ENVIRONMENT
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=APP_PORT, debug=False)
