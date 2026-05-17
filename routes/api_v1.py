import time
import json
from flask import Blueprint, jsonify, request
from flask_login import login_required
from app import db, ApiError
from services.individual_service import IndividualService
from services.entity_service import EntityService
from services.address_service import AddressService
from services.bank_account_service import BankAccountService

api_bp = Blueprint('api', __name__)
_start_time = time.time()


# --- Health ---

@api_bp.route('/health')
def health():
    try:
        db.session.execute(db.text('SELECT 1'))
        db_ok = True
    except Exception:
        db_ok = False
    return jsonify({
        'status': 'healthy' if db_ok else 'degraded',
        'uptime_seconds': int(time.time() - _start_time),
        'version': '1.0.0',
    })


# --- Individuals ---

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
    return jsonify({'user_id': uid})


@api_bp.route('/individuals', methods=['POST'])
@login_required
def save_individual():
    data = request.get_json(silent=True) or request.form.to_dict()
    ind = IndividualService.save(data)
    return jsonify(ind.to_dict()), 201


@api_bp.route('/individuals/<row_key>', methods=['PUT'])
@login_required
def update_individual(row_key):
    data = request.get_json(silent=True) or request.form.to_dict()
    ind = IndividualService.update(row_key, data)
    if not ind:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ind.to_dict())


@api_bp.route('/individuals/select-list')
@login_required
def individual_select_list():
    individuals = IndividualService.list_all()
    result = [{'id': i.row_key, 'text': i.display_name, 'email': i.public_email}
              for i in individuals if i.display_name]
    return jsonify(result)


# --- Entities ---

@api_bp.route('/entities')
@login_required
def list_entities():
    entities = EntityService.list_all()
    return jsonify([e.to_dict() for e in entities])


@api_bp.route('/entities/id/<regno>')
@login_required
def get_entity_id(regno):
    eid = EntityService.get_id(regno)
    return jsonify({'entity_id': eid})


@api_bp.route('/entities/name/<regno>')
@login_required
def get_entity_name(regno):
    name = EntityService.get_name(regno)
    return jsonify({'name': name})


@api_bp.route('/entities/select-list')
@login_required
def entity_select_list():
    entities = EntityService.list_all()
    result = [{'id': e.row_key, 'text': e.registration_name, 'regno': e.registration_number}
              for e in entities if e.registration_name]
    return jsonify(result)


@api_bp.route('/entities', methods=['POST'])
@login_required
def save_entity():
    data = request.get_json(silent=True) or request.form.to_dict()
    ent = EntityService.save(data)
    return jsonify(ent.to_dict()), 201


@api_bp.route('/entities/<row_key>', methods=['PUT'])
@login_required
def update_entity(row_key):
    data = request.get_json(silent=True) or request.form.to_dict()
    ent = EntityService.update(row_key, data)
    if not ent:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ent.to_dict())


# --- Addresses ---

@api_bp.route('/addresses/primary')
@login_required
def get_primary_address():
    email = request.args.get('email', '')
    regno = request.args.get('regno', '')
    addr = AddressService.get_primary(email, regno)
    if not addr:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(addr.to_dict())


@api_bp.route('/addresses')
@login_required
def list_addresses():
    email = request.args.get('email', '')
    if not email:
        return jsonify({'error': 'email required'}), 400
    addrs = AddressService.list_by_email(email)
    return jsonify([a.to_dict() for a in addrs])


@api_bp.route('/addresses', methods=['POST'])
@login_required
def save_address():
    data = request.get_json(silent=True) or request.form.to_dict()
    addr = AddressService.save(data)
    return jsonify(addr.to_dict()), 201


@api_bp.route('/addresses/<row_key>', methods=['PUT'])
@login_required
def update_address(row_key):
    data = request.get_json(silent=True) or request.form.to_dict()
    addr = AddressService.update(row_key, data)
    if not addr:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(addr.to_dict())


# --- Bank Accounts ---

@api_bp.route('/bank-accounts/primary')
@login_required
def get_primary_bank_account():
    email = request.args.get('email', '')
    regno = request.args.get('regno', '')
    ba = BankAccountService.get_primary(email, regno)
    if not ba:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ba.to_dict())


@api_bp.route('/bank-accounts')
@login_required
def list_bank_accounts():
    email = request.args.get('email', '')
    if not email:
        return jsonify({'error': 'email required'}), 400
    bas = BankAccountService.list_by_email(email)
    return jsonify([ba.to_dict() for ba in bas])


@api_bp.route('/bank-accounts', methods=['POST'])
@login_required
def save_bank_account():
    data = request.get_json(silent=True) or request.form.to_dict()
    ba = BankAccountService.save(data)
    return jsonify(ba.to_dict()), 201


@api_bp.route('/bank-accounts/<row_key>', methods=['PUT'])
@login_required
def update_bank_account(row_key):
    data = request.get_json(silent=True) or request.form.to_dict()
    ba = BankAccountService.update(row_key, data)
    if not ba:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(ba.to_dict())
