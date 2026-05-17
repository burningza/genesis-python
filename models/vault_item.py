from app import db
from datetime import datetime, timezone
import uuid


class VaultItem(db.Model):
    __tablename__ = 'vault_items'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64))
    user_id = db.Column(db.String(64), index=True)
    file_name = db.Column(db.String(512))
    file_type = db.Column(db.String(128))
    file_size = db.Column(db.Integer)
    signed = db.Column(db.Boolean, default=False)
    file_path = db.Column(db.String(1024))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'RowKey': self.row_key,
            'FileName': self.file_name,
            'FileType': self.file_type,
            'FileSize': self.file_size,
            'Signed': self.signed,
            'CreatedAt': self.created_at.isoformat() if self.created_at else None,
        }
