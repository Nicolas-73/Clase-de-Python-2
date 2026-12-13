from flask import request
from flask_restful import Resource
from db import db
from schemas import BookSchema
from utils import CloudinaryHelper
from models import BookModel
from pydantic import ValidationError

cloudinary_helper = CloudinaryHelper()

class BookResource(Resource):
    def post(self):
        try:
            data = request.form
            validated_data = BookSchema(**data)
            image = request.files.get("image")

            if not image:
                return {
                    "msg": "Debes añadir una imagen"
                }, 400

            secure_url, public_id = cloudinary_helper.upload_images(image)

            if not secure_url:
                return {
                    "msg": "Error al subir la imagen"
                }, 400

            new_book = BookModel(
                name=validated_data.name,
                code="N-73",
                description=validated_data.description,
                image=validated_data.image,
                editorial=validated_data.editorial,
                price=validated_data.price,
                stock=validated_data.stock,
                category_id=validated_data.category_id
            )

            db.session.add(new_book)
            db.session.commit()

            return {
                "msg": "La imagen fue subida exitosamente"
            }

        except ValidationError as e:
            return {
                "msg": e.errors()
            }, 500
        
        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500

    def get(self):
        try:
            books = BookModel.query.filter_by(is_active=True)
            response = []

            for book in books:
                response.append(book.to_json())

            return response
        
        except Exception:
            return {
                "msg": "Hubo un error en el servidor"
            }, 500