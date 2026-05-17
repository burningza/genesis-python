from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

wizard_bp = Blueprint('wizard', __name__, template_folder='../templates')


@wizard_bp.route('/wizard')
@login_required
def index():
    return render_template('wizard/index.html')


@wizard_bp.route('/wizard/individual', methods=['GET', 'POST'])
@login_required
def individual():
    from forms import IndividualForm
    from services.individual_service import IndividualService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = IndividualService.get_by_email(email) if email else None

    form = IndividualForm()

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
            'accepted_terms_and_conditions': form.accepted_terms.data,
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
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    # Pre-populate from existing data
    if existing and not form.is_submitted():
        form.row_key.data = existing.row_key
        form.reg_no.data = regno
        form.email.data = email
        form.title.data = existing.title or 'Mr'
        form.initials.data = existing.initials or ''
        form.first_name.data = existing.first_name or ''
        form.last_name.data = existing.last_name or ''
        form.identification_number.data = existing.identification_number or ''
        form.passport_number.data = existing.passport_number or ''
        form.mobile_number.data = existing.mobile_number or ''
        form.tax_number.data = existing.tax_number or ''
        form.maritial_status.data = existing.marital_status or ''
        form.employment_status.data = existing.employment_status or ''

    return render_template('wizard/individual.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/entity', methods=['GET', 'POST'])
@login_required
def entity():
    from forms import EntityForm
    from services.entity_service import EntityService

    regno = request.args.get('regno', '')

    existing = EntityService.get_by_regno(regno) if regno else None
    form = EntityForm()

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
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    # Pre-populate
    if existing and not form.is_submitted():
        form.row_key.data = existing.row_key
        form.registration_name.data = existing.registration_name or ''
        form.registration_number.data = existing.registration_number or ''
        form.trading_name.data = existing.trading_name or ''
        form.registered_type.data = existing.registered_type or ''
        form.industry.data = existing.industry or ''
        form.country_of_incorporation.data = existing.country_of_incorporation or ''
        form.country_of_registration.data = existing.country_of_registration or ''

    return render_template('wizard/entity.html', form=form)


@wizard_bp.route('/wizard/address', methods=['GET', 'POST'])
@login_required
def address():
    from forms import AddressForm
    from services.address_service import AddressService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = AddressService.get_primary(email) if email else None
    form = AddressForm()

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
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    # Pre-populate
    if existing and not form.is_submitted():
        form.row_key.data = existing.row_key
        form.public_email.data = email
        form.reg_no.data = regno
        form.address_type.data = existing.address_type or 'Residential'
        form.line1.data = existing.line1 or ''
        form.line2.data = existing.line2 or ''
        form.suburb_area.data = getattr(existing, 'suburb_area', '') or ''
        form.town_city.data = existing.town_city or ''
        form.state_province.data = existing.state_province or ''
        form.postal_code.data = existing.postal_code or ''
        form.country_iso.data = existing.country_iso or 'ZA'

    return render_template('wizard/address.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/bank-account', methods=['GET', 'POST'])
@login_required
def bank_account():
    from forms import BankAccountForm
    from services.bank_account_service import BankAccountService

    regno = request.args.get('regno', '')
    email = request.args.get('email', current_user.public_email)

    existing = BankAccountService.get_primary(email) if email else None
    form = BankAccountForm()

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
            return redirect(url_for('wizard.index'))
        except Exception as e:
            flash(f'Error saving: {e}', 'danger')

    # Pre-populate
    if existing and not form.is_submitted():
        form.row_key.data = existing.row_key
        form.public_email.data = email
        form.reg_no.data = regno
        form.account_holder.data = existing.account_holder or ''
        form.bank_name.data = existing.bank_name or ''
        form.branch_name.data = existing.branch_name or ''
        form.branch_code.data = existing.branch_code or ''
        form.account_number.data = existing.account_number or ''
        form.account_type.data = existing.account_type or 'Cheque'
        form.country_iso.data = existing.country_iso or 'ZA'
        form.currency_iso.data = existing.currency_iso or 'ZAR'
        form.swift_code.data = existing.swift_code or ''

    return render_template('wizard/bank_account.html', form=form, regno=regno, email=email)


@wizard_bp.route('/wizard/vault')
@login_required
def vault():
    from services.vault_service import VaultService
    from services.individual_service import IndividualService
    email = request.args.get('email', current_user.public_email)
    user_id = IndividualService.get_user_id(email) or email

    items = VaultService.list_documents(user_id)
    return render_template('wizard/vault.html', items=items, email=email)