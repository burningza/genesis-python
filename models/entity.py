from app import db
from datetime import datetime, timezone
import uuid


class Entity(db.Model):
    __tablename__ = 'entities'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64), default='entity')
    public_email = db.Column(db.String(255))
    registration_name = db.Column(db.String(256))
    registration_number = db.Column(db.String(64), index=True)
    trading_name = db.Column(db.String(256))
    display_name = db.Column(db.String(256))
    registered_type = db.Column(db.String(64))
    industry = db.Column(db.String(128))
    introducer = db.Column(db.String(128))
    non_resident_owner = db.Column(db.Boolean, default=False)
    is_listed_corporation = db.Column(db.Boolean, default=False)
    source_of_income = db.Column(db.String(128))
    source_of_funds = db.Column(db.String(128))
    source_of_wealth = db.Column(db.String(128))
    office_phone_number = db.Column(db.String(32))
    vat_number = db.Column(db.String(32))
    tax_number = db.Column(db.String(32))
    country_of_incorporation = db.Column(db.String(64))
    country_of_registration = db.Column(db.String(64))
    tax_jurisdiction = db.Column(db.String(64))
    activity_jurisdiction = db.Column(db.String(64))
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'RowKey': self.row_key,
            'RegistrationName': self.registration_name,
            'RegistrationNumber': self.registration_number,
            'TradingName': self.trading_name,
            'RegisteredType': self.registered_type,
            'Industry': self.industry,
            'CreatedBy': self.created_by,
        }

    def __repr__(self):
        return f'<Entity {self.registration_number} {self.registration_name}>'
