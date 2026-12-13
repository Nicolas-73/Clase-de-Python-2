# Dentro de un archivo resource vamos a crear toda la lógica de nuestro resource
# Resource => controlador
# Define como se debe comportar un endpoint


# 01. Se pide crear un resource que permit crear y listar clientes
# Este debe de llamarse /api/v1/clientes

from flask_restful import Resource
from flask import request
from models.clientes import ClientesModel
from db import db

# Este es la creación de mi controlador
class ClientesAddList(Resource):
    def get(self):
        clientes = ClientesModel.query.all()
        resultado_formateado = []

        for elmt in clientes:
            formato = {
                "nombre": elmt.nombre,
                "telefono": elmt.telefono,
            }
            resultado_formateado.append(formato)

            return {
                "msg": "Repuesta exitosa",
                "data": resultado_formateado
            }

    def post(self):
        data = request.json
        # 02. Validar la información
        if not data:
            return {
                "msg": "Debes de enviar información"
            }, 400

        if not data["nombre"] or not data["telefono"] or not data["direccion"]:
            return {
                "msg": "Campos icompletos"
            }, 400

        # 03. Creación de nuestro registro (llamas al modelo)
        nuevo_cliente = ClientesModel(
            nombre=data["nombre"],
            categoria=data["categoria"],
            precio=data["precio"]
        )

        # 04. Ejecución
        # Dentro de mi bd(SQLAlchemy) de datos vas a insertar
        db.session.add(nuevo_cliente)
        db.session.commit()

        return {
            "msg": "Creación exitosa"
        }, 201
# Nesecitamos un resource el cual permita
# Obtener los datos de un usuario, actualizarlos y eliminar al usuario

class ClienteListUpdateDelete(Resource):
    def get(self, id_cliente):
        cliente = ClientesModel.query.get(id_cliente)

        if not cliente:
            return {
                "msg": "No existe el cliente buscado"
            }, 404

        return cliente.to_dic()
    def put(self, id_cliente):
        cliente = ClientesModel.query.get(id_cliente)

        if not cliente:
            return {
                "msg": "No existe el cliente buscado"
            }, 404

        data = request.json

        if not data:
            return {
                "msg": "Debes de enviar la información"
            }, 400

        # Aquí ya viene la actualización de los valores
        if "nombre" in data:
            cliente.nombre = data["nombre"]

        if "telefono" in data:
            cliente.telefono = data["telefono"]

        if "direccion" in data:
            cliente.direccion = data["direccion"]

        db.session.commit()

        return cliente.to_dic()

    def delete(self, id_cliente):
        cliente = ClientesModel.query.get(id_cliente)

        if cliente is None:
            return {
                "msg": "No existe el cliente buscado"
            }, 404

        db.session.delete(cliente)
        db.session.commit()

        return {
            "msg": f"Cliente con id {id_cliente} eliminado exitosamente"
        }, 200