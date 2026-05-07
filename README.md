# catalogos-service

API REST para la gestión de clientes, domicilios y productos.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/clientes` | Crear cliente |
| GET | `/clientes` | Listar clientes |
| GET | `/clientes/{id}` | Obtener cliente |
| PUT | `/clientes/{id}` | Actualizar cliente |
| DELETE | `/clientes/{id}` | Eliminar cliente |
| POST | `/domicilios` | Crear domicilio |
| GET | `/clientes/{id}/domicilios` | Domicilios de un cliente |
| GET | `/domicilios/{id}` | Obtener domicilio |
| PUT | `/domicilios/{id}` | Actualizar domicilio |
| DELETE | `/domicilios/{id}` | Eliminar domicilio |
| POST | `/productos` | Crear producto |
| GET | `/productos` | Listar productos |
| GET | `/productos/{id}` | Obtener producto |
| PUT | `/productos/{id}` | Actualizar producto |
| DELETE | `/productos/{id}` | Eliminar producto |

## Variables de entorno

Ver `.env.example`.

## Ejecución local

```bash
cp .env.example .env
pip install -r requirements.txt
python app.py
```

