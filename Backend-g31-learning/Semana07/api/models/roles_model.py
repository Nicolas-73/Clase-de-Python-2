from db import db

class RoleModel(db.Model):
    __tablename__ = "roles"

    id:Mapped[int]