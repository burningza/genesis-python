from models.bank_account import BankAccount
from app import db


class BankAccountService:

    @staticmethod
    def get_primary(email, regno=None):
        q = BankAccount.query.filter_by(public_email=email, is_primary=True)
        return q.first()

    @staticmethod
    def list_by_email(email):
        return BankAccount.query.filter_by(public_email=email).all()

    @staticmethod
    def save(data):
        ba = BankAccount(**data)
        db.session.add(ba)
        db.session.commit()
        return ba

    @staticmethod
    def update(row_key, data):
        ba = BankAccount.query.get(row_key)
        if ba:
            for key, value in data.items():
                setattr(ba, key, value)
            db.session.commit()
        return ba
