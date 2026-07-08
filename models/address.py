from app import db
from datetime import datetime, timezone
import uuid


class IndividualAddress(db.Model):
    __tablename__ = 'addresses'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64))
    public_email = db.Column(db.String(255), index=True)
    reg_no = db.Column(db.String(64))
    address_type = db.Column(db.String(32))
    line1 = db.Column(db.String(256))
    line2 = db.Column(db.String(256))
    suburb_area = db.Column(db.String(128))
    town_city = db.Column(db.String(128))
    state_province = db.Column(db.String(128))
    country_iso = db.Column(db.String(4))
    postal_code = db.Column(db.String(16))
    country_of_residence = db.Column(db.String(128))
    is_primary = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'RowKey': self.row_key,
            'PublicEmail': self.public_email,
            'AddressType': self.address_type,
            'Line1': self.line1,
            'Line2': self.line2,
            'TownCity': self.town_city,
            'StateProvince': self.state_province,
            'CountryISO': self.country_iso,
            'PostalCode': self.postal_code,
            'CountryOfResidence': self.country_of_residence,
            'IsPrimary': self.is_primary,
        }

    def __repr__(self):
        return f'<IndividualAddress {self.public_email} {self.address_type}>'
