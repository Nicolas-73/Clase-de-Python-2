# Acá se importan todos los modelos para que SQLAlchemy los descubra.
# Cada vez que crees un modelo nuevo, importalo acá.
from .user import UserModel
from .books_models import BookModel
from .categories_model import CategoryModel
from .customers_model import CustomerModel
from .roles_model import RoleModel
from .sale_details_model import SaleDetailModel
from .sales_model import SaleModel