from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

vault_bp = Blueprint('vault', __name__, template_folder='../templates')

from models.vault_item import VaultItem


def allowed_file(filename):
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config.get('ALLOWED_EXTENSIONS', {'pdf', 'docx', 'jpg', 'jpeg', 'png'})


@vault_bp.route('/vault')
@login_required
def index():
    file_type = request.args.get('type', 'all')
    email = request.args.get('email', current_user.public_email)

    from services.individual_service import IndividualService
    user_id = IndividualService.get_user_id(email) or email

    from services.vault_service import VaultService
    if file_type != 'all' and file_type:
        items = VaultItem.query.filter_by(user_id=user_id, file_type=file_type).order_by(
            VaultItem.created_at.desc()
        ).all()
    else:
        items = VaultService.list_documents(user_id)

    return render_template('vault/index.html', items=items, email=email, active_type=file_type)


@vault_bp.route('/vault/upload', methods=['GET', 'POST'])
@login_required
def upload():
    from forms import VaultUploadForm
    from services.individual_service import IndividualService
    from services.vault_service import VaultService

    email = request.args.get('email', current_user.public_email)
    user_id = IndividualService.get_user_id(email) or email

    form = VaultUploadForm()

    if form.validate_on_submit():
        file = form.file.data
        if file and file.filename and allowed_file(file.filename):
            file_type = file.filename.rsplit('.', 1)[-1].lower()
            try:
                VaultService.upload_document(user_id, file_type, file, secure_filename(file.filename))
                flash(f'{file.filename} uploaded successfully.', 'success')
            except Exception as e:
                flash(f'Upload failed: {e}', 'danger')
        else:
            flash('Invalid file type. Allowed: PDF, DOCX, JPG, PNG.', 'danger')

        return redirect(url_for('vault.index', email=email))

    return render_template('vault/upload.html', form=form)


@vault_bp.route('/vault/download/<row_key>')
@login_required
def download(row_key):
    from services.vault_service import VaultService
    import os

    item = VaultService.get_document(row_key)
    if not item or not os.path.exists(item.file_path):
        flash('File not found.', 'danger')
        return redirect(url_for('vault.index'))

    return send_file(item.file_path, as_attachment=True, download_name=item.file_name)


@vault_bp.route('/vault/delete/<row_key>', methods=['POST'])
@login_required
def delete(row_key):
    from services.vault_service import VaultService

    item = VaultService.delete_document(row_key)
    if item:
        flash(f'{item.file_name} deleted.', 'success')
    else:
        flash('File not found.', 'danger')

    return redirect(url_for('vault.index'))


@vault_bp.route('/vault/generate', methods=['GET', 'POST'])
@login_required
def generate():
    """Generate a mandate from vault context — pre-fill signatory data."""
    from forms import VaultUploadForm
    from services.individual_service import IndividualService
    from services.entity_service import EntityService
    from services.address_service import AddressService
    from services.bank_account_service import BankAccountService
    from services.mandates.factory import MandateFactory
    from io import BytesIO
    import os

    mandate = request.args.get('mandate', 'ccm')
    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    ind = IndividualService.get_by_email(email) if email else None
    ent = EntityService.get_by_regno(regno) if regno else None
    addr = AddressService.get_primary(email) if email else None
    bank = BankAccountService.get_primary(email) if email else None

    model = {
        'mandate': mandate,
        'regno': regno,
        'email': email,
        'individual': ind.to_dict() if ind else {},
        'entity': ent.to_dict() if ent else {},
        'address': addr.to_dict() if addr else {},
        'bank_account': bank.to_dict() if bank else {},
    }

    if request.method == 'POST':
        signatory_name = request.form.get('signatory_name', '')
        sign_date = request.form.get('sign_date', '')

        if not signatory_name:
            flash('Signatory name is required.', 'danger')
            return render_template('vault/generate.html', model=model, form=VaultUploadForm())

        try:
            generator = MandateFactory.get_generator(mandate)
            if not generator:
                flash(f'Mandate generator not found: {mandate}', 'danger')
                return render_template('vault/generate.html', model=model, form=VaultUploadForm())

            tmpl_path = generator.get_template_path()
            if not tmpl_path or not os.path.exists(tmpl_path):
                flash(f'Template not found: {tmpl_path}', 'danger')
                return render_template('vault/generate.html', model=model, form=VaultUploadForm())

            with open(tmpl_path, 'rb') as f:
                tmpl_bytes = f.read()

            docx_bytes = generator.generate(
                tmpl_bytes,
                individual=model['individual'],
                entity=model['entity'],
                address=model['address'],
                bank_account=model['bank_account'],
                sign_date=sign_date,
                signatory_name=signatory_name,
            )

            user_id = IndividualService.get_user_id(email) or email
            filename = f"{mandate}_{signatory_name.replace(' ', '_')}.docx"

            from services.vault_service import VaultService
            VaultService.upload_document(
                user_id,
                mandate,
                BytesIO(docx_bytes),
                secure_filename(filename)
            )

            flash(f'{mandate.upper()} mandate generated and saved to vault.', 'success')
            return redirect(url_for('vault.index', email=email))

        except Exception as e:
            flash(f'Error generating mandate: {e}', 'danger')

    return render_template('vault/generate.html', model=model, form=VaultUploadForm())