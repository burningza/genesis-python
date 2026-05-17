from models.entity import Entity
from app import db


class EntityService:

    @staticmethod
    def get_by_regno(regno):
        return Entity.query.filter_by(registration_number=regno).first()

    @staticmethod
    def get_name(regno):
        ent = Entity.query.filter_by(registration_number=regno).first()
        return ent.registration_name if ent else None

    @staticmethod
    def get_id(regno):
        ent = Entity.query.filter_by(registration_number=regno).first()
        return ent.row_key if ent else None

    @staticmethod
    def save(data):
        ent = Entity(**data)
        db.session.add(ent)
        db.session.commit()
        return ent

    @staticmethod
    def update(row_key, data):
        ent = Entity.query.get(row_key)
        if ent:
            for key, value in data.items():
                setattr(ent, key, value)
            db.session.commit()
        return ent

    @staticmethod
    def list_all():
        return Entity.query.all()
