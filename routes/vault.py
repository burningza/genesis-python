from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file, current_app, Response
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from services.vault_service import VaultService
from services.individual_service import IndividualService
from services.address_service import AddressService
from services.bank_account_service import BankAccountService
from services.mandates.factory import MandateFactory
import os

vault_bp = Blueprint('vault', __name__, template_folder='../templates')


def allowed_file(filename):
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config.get('ALLOWED_EXTENSIONS', {'pdf', 'docx', 'jpg', 'jpeg', 'png'})


@vault_bp.route('/vault/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected.', 'danger')
            return redirect(request.url)

        file = request.files['file']
        if file.filename == '' or not allowed_file(file.filename):
            flash('Invalid file type. Allowed: PDF, DOCX, JPG, PNG.', 'danger')
            return redirect(request.url)

        email = request.form.get('email', current_user.public_email)
        user_id = IndividualService.get_user_id(email) or email
        file_type = file.filename.rsplit('.', 1)[-1].lower()

        try:
            item = VaultService.upload_document(user_id, file_type, file, file.filename)
            flash(f'Uploaded {file.filename}', 'success')
        except Exception as e:
            flash(f'Upload failed: {e}', 'danger')

        return redirect(url_for('wizard.vault', email=email))

    return render_template('vault/upload.html')


@vault_bp.route('/vault/download/<row_key>')
@login_required
def download(row_key):
    item = VaultService.get_document(row_key)
    if not item or not os.path.exists(item.file_path):
        flash('File not found.', 'danger')
        return redirect(url_for('wizard.vault'))

    return send_file(item.file_path, as_attachment=True, download_name=item.file_name)
