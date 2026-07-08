import os
from io import BytesIO
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

wizard_bp = Blueprint('wizard', __name__, template_folder='../templates')


@wizard_bp.route('/wizard')
@login_required
def index():
    email = current_user.public_email

    from services.individual_service import IndividualService
    from services.entity_service import EntityService
    from services.address_service import AddressService
    from services.bank_account_service import BankAccountService

    ind = IndividualService.get_by_email(email)
    ent = EntityService.get_by_regno(IndividualService.get_reg_no(email)) if ind else None
    addr = AddressService.get_primary(email)
    bank = BankAccountService.get_primary(email)

    completed = {
        'individual': ind is not None and bool(ind.first_name),
        'entity': ent is not None and bool(ent.registration_name),
        'address': addr is not None and bool(addr.line1),
        'bank': bank is not None and bool(bank.account_number),
    }

    regno = ent.registration_number if ent else ''
    return render_template('wizard/index.html', completed=completed, regno=regno, email=email)


@wizard_bp.route('/wizard/individual', methods=['GET', 'POST'])
@login_required
def individual():
    from forms import IndividualForm
    from services.individual_service import IndividualService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = IndividualService.get_by_email(email) if email else None

    # Build initial data from request args or existing record
    initial = {}
    if existing:
        initial = {
            'row_key': existing.row_key or '',
            'reg_no': regno,
            'title': existing.title or 'Mr',
            'initials': existing.initials or '',
            'first_name': existing.first_name or '',
            'last_name': existing.last_name or '',
            'identification_number': existing.identification_number or '',
            'passport_number': existing.passport_number or '',
            'mobile_number': existing.mobile_number or '',
            'tax_number': existing.tax_number or '',
            'marital_status': existing.marital_status or '',
            'employment_status': existing.employment_status or '',
            'born_in_za': existing.born_in_za or False,
            'za_citizen': existing.za_citizen or False,
            'us_citizen': existing.us_citizen or False,
            'us_person': existing.us_person or False,
        }
    else:
        initial = {'reg_no': regno, 'title': 'Mr'}

    form = IndividualForm(data=initial)

    if form.validate_on_submit():
        data = {
            'public_email': email,
            'reg_no': regno,
            'title': form.title.data,
            'initials': form.initials.data or '',
            'first_name': form.first_name.data,
            'last_name': form.last_name.data,
            'identification_number': form.identification_number.data or '',
            'passport_number': form.passport_number.data or '',
            'mobile_number': form.mobile_number.data or '',
            'tax_number': form.tax_number.data or '',
            'marital_status': form.marital_status.data or '',
            'employment_status': form.employment_status.data or '',
            'born_in_za': form.born_in_za.data,
            'za_citizen': form.za_citizen.data,
            'us_citizen': form.us_citizen.data,
            'us_person': form.us_person.data,
            # accepted_terms is validated by the form; there is no DB column for it
            'created_by': current_user.public_email,
        }

        # Handle file uploads
        for field_name in ['id_document', 'passport_doc', 'tax_certificate']:
            file = getattr(form, field_name).data
            if file and file.filename:
                from services.vault_service import VaultService
                user_id = IndividualService.get_user_id(email) or email
                safe_name = secure_filename(file.filename)
                VaultService.upload_document(user_id, field_name, file, safe_name)

        row_key = form.row_key.data
        try:
            if row_key:
                IndividualService.update(row_key, data)
                flash('Individual updated.', 'success')
            else:
                IndividualService.save(data)
                flash('Individual created.', 'success')

            # "Save & Next" goes to entity step
            if request.form.get('action') == 'next':
                return redirect(url_for('wizard.entity', regno=regno))
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    return render_template('wizard/individual.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/entity', methods=['GET', 'POST'])
@login_required
def entity():
    from forms import EntityForm
    from services.entity_service import EntityService

    regno = request.args.get('regno', '')

    existing = EntityService.get_by_regno(regno) if regno else None

    initial = {}
    if existing:
        initial = {
            'row_key': existing.row_key or '',
            'registration_name': existing.registration_name or '',
            'registration_number': existing.registration_number or regno,
            'trading_name': existing.trading_name or '',
            'registered_type': existing.registered_type or '',
            'industry': existing.industry or '',
            'country_of_incorporation': existing.country_of_incorporation or 'ZA',
            'country_of_registration': existing.country_of_registration or 'ZA',
            'tax_jurisdiction': getattr(existing, 'tax_jurisdiction', '') or '',
            'activity_jurisdiction': getattr(existing, 'activity_jurisdiction', '') or '',
            'introducer': getattr(existing, 'introducer', '') or '',
            'non_resident_owner': getattr(existing, 'non_resident_owner', False),
            'is_listed_corporation': getattr(existing, 'is_listed_corporation', False),
            'office_phone_number': getattr(existing, 'office_phone_number', '') or '',
            'vat_number': getattr(existing, 'vat_number', '') or '',
            'tax_number': getattr(existing, 'tax_number', '') or '',
            'source_of_income': getattr(existing, 'source_of_income', '') or '',
            'source_of_funds': getattr(existing, 'source_of_funds', '') or '',
            'source_of_wealth': getattr(existing, 'source_of_wealth', '') or '',
        }
    else:
        initial = {'registration_number': regno}

    form = EntityForm(data=initial)

    if form.validate_on_submit():
        data = {
            'registration_name': form.registration_name.data,
            'registration_number': form.registration_number.data,
            'trading_name': form.trading_name.data or '',
            'registered_type': form.registered_type.data,
            'industry': form.industry.data or '',
            'country_of_incorporation': form.country_of_incorporation.data,
            'country_of_registration': form.country_of_registration.data,
            'tax_jurisdiction': form.tax_jurisdiction.data or '',
            'activity_jurisdiction': form.activity_jurisdiction.data or '',
            'introducer': form.introducer.data or '',
            'non_resident_owner': form.non_resident_owner.data,
            'is_listed_corporation': form.is_listed_corporation.data,
            'office_phone_number': form.office_phone_number.data or '',
            'vat_number': form.vat_number.data or '',
            'tax_number': form.tax_number.data or '',
            'source_of_income': form.source_of_income.data or '',
            'source_of_funds': form.source_of_funds.data or '',
            'source_of_wealth': form.source_of_wealth.data or '',
            'created_by': current_user.public_email,
        }

        # Handle file uploads
        for field_name in ['cipc_certificate', 'shareholder_agreement', 'organogram']:
            file = getattr(form, field_name).data
            if file and file.filename:
                from services.vault_service import VaultService
                user_id = regno or current_user.public_email
                safe_name = secure_filename(file.filename)
                VaultService.upload_document(user_id, field_name, file, safe_name)

        row_key = form.row_key.data
        try:
            if row_key:
                EntityService.update(row_key, data)
                flash('Entity updated.', 'success')
            else:
                EntityService.save(data)
                flash('Entity created.', 'success')

            if request.form.get('action') == 'next':
                return redirect(url_for('wizard.address', regno=regno, email=current_user.public_email))
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    return render_template('wizard/entity.html', form=form)


@wizard_bp.route('/wizard/address', methods=['GET', 'POST'])
@login_required
def address():
    from forms import AddressForm
    from services.address_service import AddressService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = AddressService.get_primary(email) if email else None

    initial = {}
    if existing:
        initial = {
            'row_key': existing.row_key or '',
            'public_email': email,
            'reg_no': regno,
            'address_type': existing.address_type or 'Residential',
            'line1': existing.line1 or '',
            'line2': existing.line2 or '',
            'suburb_area': getattr(existing, 'suburb_area', '') or '',
            'town_city': existing.town_city or '',
            'state_province': existing.state_province or '',
            'postal_code': existing.postal_code or '',
            'country_iso': existing.country_iso or 'ZA',
            'country_of_residence': existing.country_of_residence or 'South Africa',
            'is_primary': existing.is_primary or True,
        }
    else:
        initial = {'public_email': email, 'reg_no': regno, 'country_iso': 'ZA', 'is_primary': True}

    form = AddressForm(data=initial)

    if form.validate_on_submit():
        data = {
            'public_email': email,
            'reg_no': regno,
            'address_type': form.address_type.data,
            'line1': form.line1.data,
            'line2': form.line2.data or '',
            'suburb_area': form.suburb_area.data or '',
            'town_city': form.town_city.data,
            'state_province': form.state_province.data or '',
            'postal_code': form.postal_code.data,
            'country_iso': form.country_iso.data,
            'country_of_residence': form.country_of_residence.data or '',
            'is_primary': form.is_primary.data,
            'created_by': current_user.public_email,
        }

        # Handle file uploads
        for field_name in ['proof_of_residence', 'utility_bill', 'phone_bill', 'cohabitant_declaration']:
            file = getattr(form, field_name).data
            if file and file.filename:
                from services.vault_service import VaultService
                user_id = email
                safe_name = secure_filename(file.filename)
                VaultService.upload_document(user_id, field_name, file, safe_name)

        row_key = form.row_key.data
        try:
            if row_key:
                AddressService.update(row_key, data)
                flash('Address updated.', 'success')
            else:
                AddressService.save(data)
                flash('Address saved.', 'success')

            if request.form.get('action') == 'next':
                return redirect(url_for('wizard.bank_account', regno=regno, email=email))
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    return render_template('wizard/address.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/bank-account', methods=['GET', 'POST'])
@login_required
def bank_account():
    from forms import BankAccountForm
    from services.bank_account_service import BankAccountService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = BankAccountService.get_primary(email) if email else None

    initial = {}
    if existing:
        initial = {
            'row_key': existing.row_key or '',
            'public_email': email,
            'reg_no': regno,
            'account_holder': existing.account_holder or '',
            'bank_name': existing.bank_name or '',
            'branch_name': getattr(existing, 'branch_name', '') or '',
            'branch_code': existing.branch_code or '',
            'account_number': existing.account_number or '',
            'account_type': existing.account_type or 'Cheque',
            'country_iso': existing.country_iso or 'ZA',
            'currency_iso': existing.currency_iso or 'ZAR',
            'swift_code': existing.swift_code or '',
            'is_primary': existing.is_primary or True,
        }
    else:
        initial = {'public_email': email, 'reg_no': regno, 'country_iso': 'ZA', 'currency_iso': 'ZAR', 'account_type': 'Cheque', 'is_primary': True}

    form = BankAccountForm(data=initial)

    if form.validate_on_submit():
        data = {
            'public_email': email,
            'reg_no': regno,
            'account_holder': form.account_holder.data,
            'bank_name': form.bank_name.data,
            'branch_name': form.branch_name.data or '',
            'branch_code': form.branch_code.data,
            'account_number': form.account_number.data,
            'account_type': form.account_type.data,
            'country_iso': form.country_iso.data,
            'currency_iso': form.currency_iso.data,
            'swift_code': form.swift_code.data or '',
            'is_primary': form.is_primary.data,
            'created_by': current_user.public_email,
        }

        # Handle file uploads
        for field_name in ['bank_statement', 'account_confirmation']:
            file = getattr(form, field_name).data
            if file and file.filename:
                from services.vault_service import VaultService
                user_id = email
                safe_name = secure_filename(file.filename)
                VaultService.upload_document(user_id, field_name, file, safe_name)

        row_key = form.row_key.data
        try:
            if row_key:
                BankAccountService.update(row_key, data)
                flash('Bank account updated.', 'success')
            else:
                BankAccountService.save(data)
                flash('Bank account saved.', 'success')

            if request.form.get('action') == 'next':
                return redirect(url_for('wizard.signature', regno=regno, email=email))
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    return render_template('wizard/bank_account.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/signature', methods=['GET', 'POST'])
@login_required
def signature():
    from services.individual_service import IndividualService
    from services.entity_service import EntityService
    from services.address_service import AddressService
    from services.bank_account_service import BankAccountService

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

        if not signatory_name:
            flash('Signatory name is required.', 'danger')
            return render_template('wizard/signature.html', model=model)

        try:
            from services.mandates.factory import MandateFactory

            generator = MandateFactory.get_generator(mandate)
            if not generator:
                flash(f'Mandate generator not found: {mandate}', 'danger')
                return render_template('wizard/signature.html', model=model)

            tmpl_path = generator.get_template_path()
            if not tmpl_path or not os.path.exists(tmpl_path):
                flash(f'Template not found for: {mandate}', 'danger')
                return render_template('wizard/signature.html', model=model)

            with open(tmpl_path, 'rb') as f:
                tmpl_bytes = f.read()

            kwargs = {
                'individual': model['individual'],
                'entity': model['entity'],
                'address': model['address'],
                'bank_account': model['bank_account'],
                'sign_date': request.form.get('sign_date', ''),
                'signatory_name': signatory_name,
            }

            docx_bytes = generator.generate(tmpl_bytes, **kwargs)

            from services.vault_service import VaultService

            user_id = IndividualService.get_user_id(email) or email
            filename = f"{mandate}_{signatory_name.replace(' ', '_')}.docx"

            VaultService.upload_document(
                user_id,
                mandate,
                BytesIO(docx_bytes),
                secure_filename(filename)
            )

            flash(f'{mandate.upper()} mandate generated and saved to vault.', 'success')
            return redirect(url_for('wizard.vault', email=email))

        except Exception as e:
            flash(f'Error generating mandate: {e}', 'danger')

    return render_template('wizard/signature.html', model=model)


@wizard_bp.route('/wizard/vault')
@login_required
def vault():
    from services.vault_service import VaultService
    from services.individual_service import IndividualService
    email = request.args.get('email', current_user.public_email)
    user_id = IndividualService.get_user_id(email) or email

    items = VaultService.list_documents(user_id)
    return render_template('wizard/vault.html', items=items, email=email)