# Aqui vamos a crear nuestro archivo base (cerebro) 🧠
# Crear el servidor
from flask import Flask
from db import db  # SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

# Configuraciones
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:73papafrita404@localhost:5432/restaurante"
# Integracion de SQLAlchemy en mi proyecto
db.init_app(app)
# Ejecución de Flask Migrate
migrate = Migrate(app, db)

# Importación de los modelos
from models.clientes import ClientesModel
from models.pedidos import PedidosModel
from models.platos import PlatosModel
from models.demo import DemoModel

if __name__ == "__main__":
   app.run(debug=True)