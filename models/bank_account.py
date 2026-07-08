from app import db
from datetime import datetime, timezone
import uuid


class BankAccount(db.Model):
    __tablename__ = 'bank_accounts'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64))
    public_email = db.Column(db.String(255), index=True)
    reg_no = db.Column(db.String(64))
    account_holder = db.Column(db.String(256))
    bank_name = db.Column(db.String(128))
    branch_code = db.Column(db.String(16))
    branch_name = db.Column(db.String(128))
    account_number = db.Column(db.String(64))
    account_type = db.Column(db.String(32))
    country_iso = db.Column(db.String(4))
    currency_iso = db.Column(db.String(4))
    swift_code = db.Column(db.String(16))
    is_primary = db.Column(db.Boolean, default=False)
    is_disabled = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'RowKey': self.row_key,
            'AccountHolder': self.account_holder,
            'BankName': self.bank_name,
            'BranchCode': self.branch_code,
            'BranchName': self.branch_name,
            'AccountNumber': self.account_number,
            'AccountType': self.account_type,
            'CountryISO': self.country_iso,
            'CurrencyISO': self.currency_iso,
            'SwiftCode': self.swift_code,
            'IsPrimary': self.is_primary,
        }
