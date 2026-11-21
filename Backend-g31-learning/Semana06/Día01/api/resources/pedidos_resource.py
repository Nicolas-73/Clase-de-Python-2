from flask_restful import Resource
from models.pedidos import PedidosModel
from models.clientes import ClientesModel
from models.platos import PlatosModel

class PedidosList(Resource):
    def get(self):
        pedidos = PedidosModel.query.join(ClientesModel).add_column(ClientesModel.nombre).all()

        print(pedidos)

        resultado_formateado = []

        for elmt in pedidos:
            formato = {
                "id_pedido": elmt.id_pedido,
                "cantidad": elmt.cantidad,
                "total": elmt.total,
                "id_cliente": elmt.id_cliente,
                "id_plato": elmt.id_plato
            }

        return {
            "msg": "Respuesta exitosa"
        }