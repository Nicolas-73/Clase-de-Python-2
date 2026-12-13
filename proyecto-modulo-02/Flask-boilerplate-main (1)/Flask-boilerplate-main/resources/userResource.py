from flask_restful import Resource
from flask import request
from db import db
from schemas import UserRegisterSchema, UserLoginSchema
from models import UserModel
import bcrypt
from flask_jwt_extended import create_access_token

class RegisterResource(Resource):
    def post(self):
        try:
            data = request.get_json()
            validated_data = UserRegisterSchema(**data)

            existing_user = UserModel.query.filter_by(email=validated_data.email).first()

            if existing_user:
                return {
                    "msg": "Email ya registrado"
                }, 400

            bytes_password = validated_data.password.encode('utf-8')
            hashed_password = bcrypt.hashpw(bytes_password, bcrypt.gensalt())
            final_password = hashed_password.decode("utf-8")

            new_user = UserModel(
                name=validated_data.name,
                last_name=validated_data.last_name,
                email=validated_data.email,
                password=final_password,
                role_id=2
            )

            db.session.add(new_user)
            db.session.commit()

            return {
                "msg": "Usuario creado exitosamente"
            }

        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500

class LoginResource(Resource):
    def post(self):
        try:
            data = request.get_json()
            validated_data = UserLoginSchema(**data)

            user = UserModel.query.filter_by(email=validated_data.email).first()

            if not user:
                return {
                    "msg": "Email o password inválido"
                }, 401

            bytes_password = validated_data.password.encode("utf-8")
            bytes_hashed_password = user.password.encode("utf-8")
            password_verified = bcrypt.checkpw(bytes_password, bytes_hashed_password)

            if not password_verified:
                return {
                    "msg": "Email o password inválido"
                }, 401

            acces_token = create_access_token(identity=str(user.id),
                                              additional_claims={
                                                  "name": user.name,
                                                  "last_name": user.last_name,
                                                  "role": user.role_id
                                              })

            return {
                "msg": "Inicio de sesión exitoso",
                "access_token": acces_token
            }

        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500