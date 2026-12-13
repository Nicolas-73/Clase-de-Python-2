# Aqui vamos a crear nuestro archivo base (cerebro) 🧠
# Crear el servidor
from flask import Flask
from db import db  # SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api

app = Flask(__name__)

# Configuraciones
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:73papafrita404@localhost:5432/restaurante"
# Integracion de SQLAlchemy en mi proyecto
db.init_app(app)
# Ejecución de Flask Migrate
migrate = Migrate(app, db)
api = Api(app)

# Importación de los modelos
from models.clientes import ClientesModel
from models.pedidos import PedidosModel
from models.platos import PlatosModel
from models.demo import DemoModel

# Aquí vamos a definir nuestros endpoints
from resources.clientes_resource import ClientesAddList, ClienteListUpdateDelete
from resources.platos_resource import PlatosAddList, PlatoListUpdateDelete
from resources.pedidos_resource import PedidosList

api.add_resource(ClientesAddList, "/api/v1/clientes")
api.add_resource(PlatosAddList, "/api/v1/platos")
api.add_resource(ClienteListUpdateDelete, "/api/v1/clientes/<int:id_cliente>")
api.add_resource(PlatoListUpdateDelete, "/api/v1/platos/<int:id_platos>")

if __name__ == "__main__":
   app.run(debug=True)