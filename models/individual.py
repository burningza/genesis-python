from app import db
from datetime import datetime, timezone
import uuid


class Individual(db.Model):
    __tablename__ = 'individuals'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64), default='individual', nullable=False)
    public_email = db.Column(db.String(255), index=True)
    reg_no = db.Column(db.String(64))
    last_name = db.Column(db.String(128))
    first_name = db.Column(db.String(128))
    middle_names = db.Column(db.String(128))
    initials = db.Column(db.String(16))
    title = db.Column(db.String(16))
    display_name = db.Column(db.String(256))
    identification_number = db.Column(db.String(64), index=True)
    passport_number = db.Column(db.String(64))
    mobile_number = db.Column(db.String(32))
    tax_number = db.Column(db.String(32))
    marital_status = db.Column(db.String(32))
    employment_status = db.Column(db.String(32))
    born_in_za = db.Column(db.Boolean, default=False)
    za_citizen = db.Column(db.Boolean, default=False)
    us_citizen = db.Column(db.Boolean, default=False)
    us_person = db.Column(db.Boolean, default=False)
    role = db.Column(db.String(64))
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        """Serialise to dict matching the original Azure Function JSON contract."""
        return {
            'RowKey': self.row_key,
            'PublicEmail': self.public_email,
            'FirstName': self.first_name,
            'LastName': self.last_name,
            'MiddleNames': self.middle_names,
            'Initials': self.initials,
            'Title': self.title,
            'DisplayName': self.display_name,
            'IdentificationNumber': self.identification_number,
            'PassportNumber': self.passport_number,
            'MobileNumber': self.mobile_number,
            'TaxNumber': self.tax_number,
            'MaritalStatus': self.marital_status,
            'EmploymentStatus': self.employment_status,
            'CreatedBy': self.created_by,
        }

    def __repr__(self):
        return f'<Individual {self.public_email} {self.display_name}>'
