from flask import request
from flask_restful import Resource
from db import db
from models import CustomerModel
from schemas import CategorySchema
from pydantic import ValidationError

class CustomerResource(Resource):
    def get(self):
        try:
            customers = CustomerModel.query.all()
            result = []
            for customer in customers:
                result.append(customer.to_json())

            return result
        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500

    def post(self):
        try:
            data = request.get_json()
            # kwargs =>
            validated_data = CategorySchema(**data)
            new_customer = CustomerModel(name=validated_data.name,
                          last_name=validated_data.last_name,
                          email=validated_data.email,
                          document_number=validated_data.document_number,
                          address=validated_data.address)
            db.session.add(new_customer)
            db.session.commit()
            return {
                "msg": "Clente creado exitosamente"
            }, 201

        except ValidationError as e:
            return {
                "error": e.errors()
            }, 400
        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500