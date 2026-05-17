from app import db, login_manager
from datetime import datetime, timezone
from flask_login import UserMixin
import uuid


class UserAccount(UserMixin, db.Model):
    __tablename__ = 'user_accounts'

    row_key = db.Column(db.String(64), primary_key=True,
                        default=lambda: str(uuid.uuid4()))
    partition_key = db.Column(db.String(64), default='user')
    public_email = db.Column(db.String(255), unique=True, nullable=False)
    display_name = db.Column(db.String(256))
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(64), default='User')
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Flask-Login requires `id` property
    def get_id(self):
        return self.row_key

    def has_role(self, role_name):
        """Check if user has a specific role."""
        return self.role == role_name or self.role == 'Administrator'

    def __repr__(self):
        return f'<UserAccount {self.public_email} [{self.role}]>'
