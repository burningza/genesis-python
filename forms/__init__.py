from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms import (
    StringField, SelectField, BooleanField, SubmitField,
    HiddenField, TelField, DecimalField
)
from wtforms.validators import DataRequired, Email, Length, Optional, Regexp


COUNTRIES = [
    ('ZA', 'South Africa'),
    ('BW', 'Botswana'),
    ('NA', 'Namibia'),
    ('GB', 'United Kingdom'),
    ('US', 'United States'),
    ('ZW', 'Zimbabwe'),
    ('MU', 'Mauritius'),
    ('SZ', 'Eswatini'),
    ('', 'Other'),
]

TITLES = [
    ('Mr', 'Mr'),
    ('Mrs', 'Mrs'),
    ('Ms', 'Ms'),
    ('Miss', 'Miss'),
    ('Dr', 'Dr'),
    ('Prof', 'Prof'),
    ('Adv', 'Advocate'),
    ('Rev', 'Reverend'),
]

MARITAL_STATUS = [
    ('', '-- Select --'),
    ('Single', 'Single'),
    ('Married', 'Married'),
    ('Divorced', 'Divorced'),
    ('Widowed', 'Widowed'),
    ('Life Partner', 'Life Partner'),
]

EMPLOYMENT_STATUS = [
    ('', '-- Select --'),
    ('Employed', 'Employed'),
    ('Self-Employed', 'Self-Employed'),
    ('Unemployed', 'Unemployed'),
    ('Retired', 'Retired'),
    ('Student', 'Student'),
    ('Student', 'Student'),
    ('Other', 'Other'),
]

REGISTERED_TYPES = [
    ('', '-- Select --'),
    ('Private Company', 'Private Company'),
    ('Public Company', 'Public Company'),
    ('Close Corporation', 'Close Corporation'),
    ('Partnership', 'Partnership'),
    ('Sole Proprietor', 'Sole Proprietor'),
    ('Trust', 'Trust'),
    ('Non-Profit Organisation', 'Non-Profit Organisation'),
    ('Government', 'Government'),
]

INDUSTRIES = [
    ('', '-- Select --'),
    ('Technology', 'Technology'),
    ('Finance', 'Finance & Banking'),
    ('Healthcare', 'Healthcare'),
    ('Retail', 'Retail & Commerce'),
    ('Manufacturing', 'Manufacturing'),
    ('Construction', 'Construction'),
    ('Transport', 'Transport & Logistics'),
    ('Energy', 'Energy & Mining'),
    ('Agriculture', 'Agriculture'),
    ('Education', 'Education'),
    ('Legal', 'Legal Services'),
    ('Accounting', 'Accounting & Auditing'),
    ('Real Estate', 'Real Estate'),
    ('Insurance', 'Insurance'),
    ('Telecommunications', 'Telecommunications'),
    ('Hospitality', 'Hospitality & Tourism'),
    ('Media', 'Media & Entertainment'),
    ('Import/Export', 'Import/Export'),
    ('Other', 'Other'),
]

ADDRESS_TYPES = [
    ('Residential', 'Residential'),
    ('Business', 'Business'),
    ('Postal', 'Postal'),
]

ACCOUNT_TYPES = [
    ('Cheque', 'Cheque'),
    ('Savings', 'Savings'),
    ('Current', 'Current'),
    ('Transmission', 'Transmission'),
]

CURRENCIES = [
    ('ZAR', 'ZAR - South African Rand'),
    ('USD', 'USD - US Dollar'),
    ('EUR', 'EUR - Euro'),
    ('GBP', 'GBP - British Pound'),
    ('BWP', 'BWP - Botswana Pula'),
    ('NAD', 'NAD - Namibian Dollar'),
]


class IndividualForm(FlaskForm):
    row_key = HiddenField('row_key')
    reg_no = HiddenField('reg_no')
    email = HiddenField('email')

    title = SelectField('Title', choices=TITLES, validators=[DataRequired(message='Title is required.')])
    initials = StringField('Initials', validators=[
        Length(max=16, message='Initials must be 16 characters or less.')
    ])
    first_name = StringField('First Name(s)', validators=[
        DataRequired(message='First name is required.'),
        Length(max=128, message='First name must be 128 characters or less.')
    ])
    last_name = StringField('Surname', validators=[
        DataRequired(message='Surname is required.'),
        Length(max=128, message='Surname must be 128 characters or less.')
    ])
    identification_number = StringField('RSA ID Number', validators=[
        Optional(),
        Regexp(r'^\d{13}$', message='ID number must be 13 digits.')
    ])
    passport_number = StringField('Passport Number', validators=[
        Optional(),
        Length(max=64, message='Passport number must be 64 characters or less.')
    ])
    mobile_number = TelField('Mobile Number', validators=[
        Optional(),
        Regexp(r'^[\+\d\s\-\(\)\*#]{0,20}$', message='Invalid phone number.')
    ])
    tax_number = StringField('Tax Reference Number', validators=[
        Optional(),
        Length(max=64, message='Tax number must be 64 characters or less.')
    ])
    marital_status = SelectField('Marital Status', choices=MARITAL_STATUS, validators=[Optional()])
    employment_status = SelectField('Employment Status', choices=EMPLOYMENT_STATUS, validators=[Optional()])

    born_in_za = BooleanField('Born in South Africa')
    za_citizen = BooleanField('South African Citizen')
    us_citizen = BooleanField('US Person (FATCA)')
    us_person = BooleanField('US Person')

    accepted_terms = BooleanField('I accept the Terms and Conditions', validators=[
        DataRequired(message='You must accept the Terms and Conditions.')
    ])

    # Document uploads
    id_document = FileField('ID Document', validators=[
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    passport_doc = FileField('Passport', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    tax_certificate = FileField('Tax Certificate', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])

    submit = SubmitField('Save & Continue')


class EntityForm(FlaskForm):
    row_key = HiddenField('row_key')

    registration_name = StringField('Registered Name', validators=[
        DataRequired(message='Registered name is required.'),
        Length(max=256, message='Registered name must be 256 characters or less.')
    ])
    registration_number = StringField('Registration Number', validators=[
        DataRequired(message='Registration number is required.'),
        Length(max=64, message='Registration number must be 64 characters or less.')
    ])
    trading_name = StringField('Trading Name', validators=[
        Optional(),
        Length(max=256, message='Trading name must be 256 characters or less.')
    ])
    registered_type = SelectField('Entity Type', choices=REGISTERED_TYPES, validators=[
        DataRequired(message='Entity type is required.')
    ])
    industry = SelectField('Industry', choices=INDUSTRIES, validators=[Optional()])

    country_of_incorporation = SelectField('Country of Incorporation', choices=COUNTRIES, validators=[
        DataRequired(message='Country of incorporation is required.')
    ])
    country_of_registration = SelectField('Country of Registration', choices=COUNTRIES, validators=[
        DataRequired(message='Country of registration is required.')
    ])

    tax_jurisdiction = SelectField('Tax Jurisdiction', choices=COUNTRIES, validators=[Optional()])
    activity_jurisdiction = SelectField('Activity Jurisdiction', choices=COUNTRIES, validators=[Optional()])

    introducer = StringField('Introducer', validators=[Optional(), Length(max=128)])
    non_resident_owner = BooleanField('Non-Resident Owner')
    is_listed_corporation = BooleanField('Listed Corporation')
    office_phone_number = TelField('Office Phone', validators=[Optional()])
    vat_number = StringField('VAT Number', validators=[Optional(), Length(max=64)])
    tax_number = StringField('Tax Number', validators=[Optional(), Length(max=64)])
    source_of_income = StringField('Source of Income', validators=[Optional(), Length(max=128)])
    source_of_funds = StringField('Source of Funds', validators=[Optional(), Length(max=128)])
    source_of_wealth = StringField('Source of Wealth', validators=[Optional(), Length(max=128)])

    # Document uploads
    cipc_certificate = FileField('CIPC Certificate', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    shareholder_agreement = FileField('Shareholder Agreement', validators=[
        Optional(),
        FileAllowed(['pdf', 'docx'], 'Only PDF, DOCX allowed.')
    ])
    organogram = FileField('Organogram', validators=[
        Optional(),
        FileAllowed(['pdf', 'xlsx', 'docx'], 'Only PDF, XLSX, DOCX allowed.')
    ])

    submit = SubmitField('Save & Continue')


class AddressForm(FlaskForm):
    row_key = HiddenField('row_key')
    public_email = HiddenField('email')
    reg_no = HiddenField('reg_no')

    address_type = SelectField('Address Type', choices=ADDRESS_TYPES, validators=[
        DataRequired(message='Address type is required.')
    ])
    line1 = StringField('Address Line 1', validators=[
        DataRequired(message='Address line 1 is required.'),
        Length(max=256, message='Address line 1 must be 256 characters or less.')
    ])
    line2 = StringField('Address Line 2', validators=[
        Optional(),
        Length(max=256, message='Address line 2 must be 256 characters or less.')
    ])
    suburb_area = StringField('Suburb / Area', validators=[
        Optional(),
        Length(max=128, message='Suburb/Area must be 128 characters or less.')
    ])
    town_city = StringField('Town / City', validators=[
        DataRequired(message='Town/City is required.'),
        Length(max=128, message='Town/City must be 128 characters or less.')
    ])
    state_province = StringField('Province / State', validators=[
        Optional(),
        Length(max=128, message='Province/State must be 128 characters or less.')
    ])
    postal_code = StringField('Postal Code', validators=[
        DataRequired(message='Postal code is required.'),
        Length(max=16, message='Postal code must be 16 characters or less.')
    ])
    country_iso = SelectField('Country', choices=COUNTRIES, validators=[
        DataRequired(message='Country is required.')
    ])
    country_of_residence = SelectField('Country of Residence', choices=COUNTRIES, validators=[
        Optional()
    ])

    is_primary = BooleanField('Primary Address')

    # Document uploads
    proof_of_residence = FileField('Proof of Residence', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    utility_bill = FileField('Utility Bill', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    phone_bill = FileField('Phone Bill', validators=[
        Optional(),
        FileAllowed(['pdf', 'jpg', 'jpeg', 'png', 'docx'], 'Only PDF, JPG, PNG, DOCX allowed.')
    ])
    cohabitant_declaration = FileField('Co-Habitant Declaration', validators=[
        Optional(),
        FileAllowed(['pdf', 'docx'], 'Only PDF, DOCX allowed.')
    ])

    submit = SubmitField('Save & Continue')


class BankAccountForm(FlaskForm):
    row_key = HiddenField('row_key')
    public_email = HiddenField('email')
    reg_no = HiddenField('reg_no')

    account_holder = StringField('Account Holder Name', validators=[
        DataRequired(message='Account holder name is required.'),
        Length(max=256, message='Account holder name must be 256 characters or less.')
    ])
    bank_name = StringField('Bank Name', validators=[
        DataRequired(message='Bank name is required.'),
        Length(max=128, message='Bank name must be 128 characters or less.')
    ])
    branch_name = StringField('Branch Name', validators=[
        Optional(),
        Length(max=128, message='Branch name must be 128 characters or less.')
    ])
    branch_code = StringField('Branch Code', validators=[
        DataRequired(message='Branch code is required.'),
        Length(max=16, message='Branch code must be 16 characters or less.')
    ])
    account_number = StringField('Account Number', validators=[
        DataRequired(message='Account number is required.'),
        Length(max=64, message='Account number must be 64 characters or less.')
    ])
    account_type = SelectField('Account Type', choices=ACCOUNT_TYPES, validators=[
        DataRequired(message='Account type is required.')
    ])
    country_iso = SelectField('Country', choices=COUNTRIES, validators=[
        DataRequired(message='Country is required.')
    ])
    currency_iso = SelectField('Currency', choices=CURRENCIES, validators=[
        DataRequired(message='Currency is required.')
    ])
    swift_code = StringField('SWIFT / BIC Code', validators=[
        Optional(),
        Regexp(r'^[A-Z]{6}[A-Z0-9]{2}([A-Z0-9]{3})?$', message='Invalid SWIFT/BIC code format.'),
        Length(max=16, message='SWIFT code must be 16 characters or less.')
    ])

    is_primary = BooleanField('Primary Account')

    # Document uploads
    bank_statement = FileField('Bank Statement (3 months)', validators=[
        Optional(),
        FileAllowed(['pdf'], 'Only PDF allowed.')
    ])
    account_confirmation = FileField('Account Confirmation Letter', validators=[
        Optional(),
        FileAllowed(['pdf', 'docx'], 'Only PDF, DOCX allowed.')
    ])

    submit = SubmitField('Save & Continue')


class VaultUploadForm(FlaskForm):
    file = FileField('Document', validators=[
        FileRequired(message='Please select a file to upload.'),
        FileAllowed(
            ['pdf', 'docx', 'jpg', 'jpeg', 'png', 'xlsx', 'xls'],
            'Only PDF, DOCX, XLSX, JPG, PNG allowed.'
        )
    ])
    file_type = SelectField('Document Type', choices=[
        ('id', 'ID Document'),
        ('passport', 'Passport'),
        ('proof_of_residence', 'Proof of Residence'),
        ('bank_statement', 'Bank Statement'),
        ('mandate', 'Signed Mandate'),
        ('other', 'Other'),
    ], validators=[DataRequired(message='Document type is required.')])
    submit = SubmitField('Upload')