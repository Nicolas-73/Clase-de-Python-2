# Acá se importan todos los schemas de Pydantic.
# Cada vez que crees un schema nuevo, importalo acá.
from .user import UserRegisterSchema, UserLoginSchema
from .books_schemas import BookSchema