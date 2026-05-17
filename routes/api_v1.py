import time
import os
from io import BytesIO
from flask import Blueprint, jsonify, request, send_file, Response
from flask_login import login_required, current_user
from app import db, ApiError
from services.individual_service import IndividualService
from services.entity_service import EntityService
from services.address_service import AddressService
from services.bank_account_service import BankAccountService
from services.mandates.factory import MandateFactory

api_bp = Blueprint('api', __name__, url_prefix='/api/v1')

_start_time = time.time()


# ─── Health ──────────────────────────────────────────────────────────────────

@api_bp.route('/health')
def health():
    try:
        db.session.execute(db.text('SELECT 1'))
        db_ok = True
    except Exception:
        db_ok = False

    return jsonify({
        'status': 'healthy' if db_ok else 'degraded',
        'database': 'ok' if db_ok else 'unavailable',
        'uptime_seconds': int(time.time() - _start_time),
        'version': '1.0.0',
    })


# ─── Individuals ───────────────────────────────────────────────────────────────

@api_bp.route('/individuals/<email>')
@login_required
def get_individual(email):
    ind = IndividualService.get_by_email(email)
    if not ind:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ind.to_dict())


@api_bp.route('/individuals/user-id/<email>')
@login_required
def get_user_id(email):
    uid = IndividualService.get_user_id(email)
    if not uid:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({'user_id': uid})


@api_bp.route('/individuals', methods=['POST'])
@login_required
def save_individual():
    data = request.get_json() or {}
    try:
        ind = IndividualService.save(data)
        return jsonify(ind.to_dict()), 201
    except Exception as e:
        raise ApiError(str(e), 400)


@api_bp.route('/individuals/<row_key>', methods=['PUT'])
@login_required
def update_individual(row_key):
    data = request.get_json() or {}
    ind = IndividualService.update(row_key, data)
    if not ind:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ind.to_dict())


@api_bp.route('/individuals/select-list')
@login_required
def individuals_select_list():
    individuals = IndividualService.list_all()
    return jsonify([{'email': i.public_email, 'name': f'{i.first_name} {i.last_name}'} for i in individuals])


# ─── Entities ─────────────────────────────────────────────────────────────────

@api_bp.route('/entities/id/<regno>')
@login_required
def get_entity_id(regno):
    ent = EntityService.get_by_regno(regno)
    if not ent:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({'row_key': ent.row_key, 'registration_number': ent.registration_number})


@api_bp.route('/entities/name/<regno>')
@login_required
def entity_name_get(regno):
    ent = EntityService.get_by_regno(regno)
    if not ent:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({'name': ent.registration_name, 'registration_number': regno})


@api_bp.route('/entities')
@login_required
def list_entities():
    entities = EntityService.list_all()
    return jsonify([e.to_dict() for e in entities])


@api_bp.route('/entities', methods=['POST'])
@login_required
def save_entity():
    data = request.get_json() or {}
    try:
        ent = EntityService.save(data)
        return jsonify(ent.to_dict()), 201
    except Exception as e:
        raise ApiError(str(e), 400)


@api_bp.route('/entities/<row_key>', methods=['PUT'])
@login_required
def update_entity(row_key):
    data = request.get_json() or {}
    ent = EntityService.update(row_key, data)
    if not ent:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ent.to_dict())


@api_bp.route('/entities/select-list')
@login_required
def entities_select_list():
    entities = EntityService.list_all()
    return jsonify([{'regno': e.registration_number, 'name': e.registration_name} for e in entities])


# ─── Addresses ────────────────────────────────────────────────────────────────

@api_bp.route('/addresses/primary')
@login_required
def address_primary():
    email = request.args.get('email', '')
    regno = request.args.get('regno', '')
    addr = AddressService.get_primary(email) if email else None
    if not addr:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(addr.to_dict())


@api_bp.route('/addresses')
@login_required
def list_addresses():
    email = request.args.get('email', '')
    if not email:
        return jsonify({'error': 'email query param required'}), 400
    addrs = AddressService.list_by_email(email)
    return jsonify([a.to_dict() for a in addrs])


@api_bp.route('/addresses', methods=['POST'])
@login_required
def save_address():
    data = request.get_json() or {}
    try:
        addr = AddressService.save(data)
        return jsonify(addr.to_dict()), 201
    except Exception as e:
        raise ApiError(str(e), 400)


@api_bp.route('/addresses/<row_key>', methods=['PUT'])
@login_required
def update_address(row_key):
    data = request.get_json() or {}
    addr = AddressService.update(row_key, data)
    if not addr:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(addr.to_dict())


# ─── Bank Accounts ─────────────────────────────────────────────────────────────

@api_bp.route('/bank-accounts/primary')
@login_required
def bank_account_primary():
    email = request.args.get('email', '')
    bank = BankAccountService.get_primary(email) if email else None
    if not bank:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(bank.to_dict())


@api_bp.route('/bank-accounts')
@login_required
def list_bank_accounts():
    email = request.args.get('email', '')
    if not email:
        return jsonify({'error': 'email query param required'}), 400
    banks = BankAccountService.list_by_email(email)
    return jsonify([b.to_dict() for b in banks])


@api_bp.route('/bank-accounts', methods=['POST'])
@login_required
def save_bank_account():
    data = request.get_json() or {}
    try:
        bank = BankAccountService.save(data)
        return jsonify(bank.to_dict()), 201
    except Exception as e:
        raise ApiError(str(e), 400)


@api_bp.route('/bank-accounts/<row_key>', methods=['PUT'])
@login_required
def update_bank_account(row_key):
    data = request.get_json() or {}
    bank = BankAccountService.update(row_key, data)
    if not bank:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(bank.to_dict())


# ─── Mandate Download ──────────────────────────────────────────────────────────

@api_bp.route('/mandates/<name>')
@login_required
def get_mandate(name):
    """Generate and stream a mandate docx."""
    email = request.args.get('email', current_user.public_email)
    regno = request.args.get('regno', '')
    signatory_name = request.args.get('signatory_name', 'Unknown Signatory')
    sign_date = request.args.get('sign_date', '')

    ind = IndividualService.get_by_email(email) if email else None
    ent = EntityService.get_by_regno(regno) if regno else None
    addr = AddressService.get_primary(email) if email else None
    bank = BankAccountService.get_primary(email) if email else None

    generator = MandateFactory.get_generator(name)
    if not generator:
        return jsonify({'error': f'Mandate not found: {name}'}), 404

    tmpl_path = generator.get_template_path()
    if not os.path.exists(tmpl_path):
        return jsonify({'error': f'Template not found: {tmpl_path}'}), 404

    with open(tmpl_path, 'rb') as f:
        tmpl_bytes = f.read()

    docx_bytes = generator.generate(
        tmpl_bytes,
        individual=ind.to_dict() if ind else {},
        entity=ent.to_dict() if ent else {},
        address=addr.to_dict() if addr else {},
        bank_account=bank.to_dict() if bank else {},
        signatory_name=signatory_name,
        sign_date=sign_date,
    )

    return Response(
        docx_bytes,
        mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        headers={'Content-Disposition': f'attachment; filename={name}.docx'}
    )


# ─── Vault ─────────────────────────────────────────────────────────────────────

@api_bp.route('/vault')
@login_required
def vault_list():
    email = request.args.get('email', current_user.public_email)
    uid = IndividualService.get_user_id(email) or email

    from models.vault_item import VaultItem
    items = VaultItem.query.filter_by(user_id=uid).order_by(
        VaultItem.created_at.desc()
    ).all()

    return jsonify([item.to_dict() for item in items])


@api_bp.route('/vault/<row_key>/download')
@login_required
def vault_download(row_key):
    from services.vault_service import VaultService

    item = VaultService.get_document(row_key)
    if not item or not os.path.exists(item.file_path):
        return jsonify({'error': 'File not found'}), 404

    return send_file(item.file_path, as_attachment=True, download_name=item.file_name)


# ─── Wizard Completion ──────────────────────────────────────────────────────────

@api_bp.route('/wizard/completion')
@login_required
def wizard_completion():
    email = current_user.public_email

    ind = IndividualService.get_by_email(email)
    ent = EntityService.get_by_regno(IndividualService.get_reg_no(email)) if ind else None
    addr = AddressService.get_primary(email)
    bank = BankAccountService.get_primary(email)

    return jsonify({
        'individual': ind is not None and bool(ind.first_name),
        'entity': ent is not None and bool(ent.registration_name),
        'address': addr is not None and bool(addr.line1),
        'bank': bank is not None and bool(bank.account_number),
    })