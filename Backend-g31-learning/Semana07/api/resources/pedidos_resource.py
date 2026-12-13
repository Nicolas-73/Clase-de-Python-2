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
                "id_pedido": elmt[0].id_pedido,
                "cantidad": elmt[0].cantidad,
                "total": elmt[0].total,
                "cliente": {
                    "id_cliente": elmt[0].id_cliente,
                    "nombre": elmt[1]
                },
            }

            resultado_formateado.append(formato)
        return resultado_formateado