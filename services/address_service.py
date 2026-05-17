from models.address import IndividualAddress
from app import db


class AddressService:

    @staticmethod
    def get_primary(email, regno=None):
        q = IndividualAddress.query.filter_by(public_email=email, is_primary=True)
        return q.first()

    @staticmethod
    def list_by_email(email):
        return IndividualAddress.query.filter_by(public_email=email).all()

    @staticmethod
    def save(data):
        addr = IndividualAddress(**data)
        db.session.add(addr)
        db.session.commit()
        return addr

    @staticmethod
    def update(row_key, data):
        addr = IndividualAddress.query.get(row_key)
        if addr:
            for key, value in data.items():
                setattr(addr, key, value)
            db.session.commit()
        return addr
