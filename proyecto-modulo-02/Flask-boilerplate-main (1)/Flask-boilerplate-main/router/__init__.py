from flask_restful import Api
from resources import BookResource

def register_routes(api: Api):
    api.add_resource(BookResource, "/api/v1/books")