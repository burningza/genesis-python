from models.individual import Individual
from app import db


class IndividualService:

    @staticmethod
    def get_by_email(email):
        return Individual.query.filter_by(public_email=email).first()

    @staticmethod
    def get_by_id(row_key):
        return Individual.query.get(row_key)

    @staticmethod
    def get_user_id(email):
        ind = Individual.query.filter_by(public_email=email).first()
        return ind.row_key if ind else None

    @staticmethod
    def save(data):
        ind = Individual(**data)
        db.session.add(ind)
        db.session.commit()
        return ind

    @staticmethod
    def update(row_key, data):
        ind = Individual.query.get(row_key)
        if ind:
            for key, value in data.items():
                setattr(ind, key, value)
            db.session.commit()
        return ind

    @staticmethod
    def get_reg_no(email):
        ind = Individual.query.filter_by(public_email=email).first()
        return ind.reg_no if ind else None

    @staticmethod
    def list_all():
        return Individual.query.all()
