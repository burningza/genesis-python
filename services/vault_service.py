import os
import uuid
from flask import current_app
from models.vault_item import VaultItem
from app import db


class VaultService:

    @staticmethod
    def _get_vault_path(user_id):
        base = current_app.config['VAULT_PATH']
        path = os.path.join(base, user_id)
        os.makedirs(path, exist_ok=True)
        return path

    @staticmethod
    def upload_document(user_id, file_type, file_stream, filename):
        vault_dir = VaultService._get_vault_path(user_id)
        safe_name = f'{uuid.uuid4().hex}_{filename}'
        file_path = os.path.join(vault_dir, safe_name)
        file_stream.save(file_path)

        item = VaultItem(
            user_id=user_id,
            file_name=filename,
            file_type=file_type,
            file_size=os.path.getsize(file_path),
            file_path=file_path,
        )
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def list_documents(user_id):
        return VaultItem.query.filter_by(user_id=user_id).order_by(
            VaultItem.created_at.desc()
        ).all()

    @staticmethod
    def get_document(row_key):
        return VaultItem.query.get(row_key)

    @staticmethod
    def delete_document(row_key):
        item = VaultItem.query.get(row_key)
        if item:
            if os.path.exists(item.file_path):
                os.remove(item.file_path)
            db.session.delete(item)
            db.session.commit()
        return item
