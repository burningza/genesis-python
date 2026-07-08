#!/usr/bin/env python
"""Seed the database with realistic dummy data for demo purposes."""
from app import create_app, db
from models import Individual, Entity, IndividualAddress, BankAccount, UserAccount
from werkzeug.security import generate_password_hash
import uuid
import os


def seed():
    app = create_app()
    with app.app_context():
        db.create_all()

        # Skip if already seeded
        if UserAccount.query.first():
            print('Database already seeded. Skipping.')
            return

        # --- Users ---
        admin = UserAccount(
            row_key=str(uuid.uuid4()), partition_key='user',
            public_email='admin@genesis.local', display_name='Admin User',
            password_hash=generate_password_hash('admin123'),
            role='Administrator'
        )
        rep = UserAccount(
            row_key=str(uuid.uuid4()), partition_key='user',
            public_email='rep@genesis.local', display_name='Demo Representative',
            password_hash=generate_password_hash('rep123'),
            role='Representative'
        )
        test = UserAccount(
            row_key=str(uuid.uuid4()), partition_key='user',
            public_email='test@genesis.local', display_name='Test Individual',
            password_hash=generate_password_hash('test123'),
            role='Individual'
        )
        db.session.add_all([admin, rep, test])
        db.session.flush()

        # --- Individuals ---
        ind1 = Individual(
            public_email='john.doe@email.com', first_name='John', last_name='Doe',
            initials='JD', title='Mr', display_name='John Doe',
            identification_number='800101 5000 08 1',
            mobile_number='+27 82 555 0101', tax_number='1234567890',
            marital_status='Married', employment_status='Employed',
            born_in_za=True, za_citizen=True,
            role='User', created_by='rep@genesis.local'
        )
        ind2 = Individual(
            public_email='jane.smith@email.com', first_name='Jane', last_name='Smith',
            initials='JS', title='Mrs', display_name='Jane Smith',
            identification_number='820515 0123 08 2',
            mobile_number='+27 82 555 0102', tax_number='2345678901',
            marital_status='Married', employment_status='Self-Employed',
            born_in_za=True, za_citizen=True,
            role='User', created_by='rep@genesis.local'
        )
        ind3 = Individual(
            public_email='bob.johnson@email.com', first_name='Robert', last_name='Johnson',
            middle_names='William', initials='RWJ', title='Mr',
            display_name='Robert Johnson',
            identification_number='780312 1234 08 8',
            mobile_number='+27 83 555 0103', tax_number='3456789012',
            marital_status='Single', employment_status='Employed',
            born_in_za=False, za_citizen=True,
            role='User', created_by='rep@genesis.local'
        )
        db.session.add_all([ind1, ind2, ind3])
        db.session.flush()

        # --- Addresses ---
        addr1 = IndividualAddress(
            public_email='john.doe@email.com', address_type='Residential',
            line1='42 Oak Avenue', line2='Constantia Park',
            town_city='Pretoria', state_province='Gauteng',
            country_iso='ZA', postal_code='0181', is_primary=True,
            country_of_residence='South Africa', created_by='rep@genesis.local'
        )
        addr2 = IndividualAddress(
            public_email='jane.smith@email.com', address_type='Residential',
            line1='15 Beach Road', line2='Mouille Point',
            town_city='Cape Town', state_province='Western Cape',
            country_iso='ZA', postal_code='8001', is_primary=True,
            country_of_residence='South Africa', created_by='rep@genesis.local'
        )
        addr3 = IndividualAddress(
            public_email='bob.johnson@email.com', address_type='Residential',
            line1='88 High Street', line2='Bryanston',
            town_city='Johannesburg', state_province='Gauteng',
            country_iso='ZA', postal_code='2191', is_primary=True,
            country_of_residence='South Africa', created_by='rep@genesis.local'
        )
        db.session.add_all([addr1, addr2, addr3])

        # --- Bank Accounts ---
        bank1 = BankAccount(
            public_email='john.doe@email.com', account_holder='John Doe',
            bank_name='First National Bank', branch_code='250655',
            branch_name='FNB Pretoria',
            account_number='62819027834', account_type='Cheque',
            country_iso='ZA', currency_iso='ZAR',
            swift_code='FIRNZAJJ', is_primary=True,
            created_by='rep@genesis.local'
        )
        bank2 = BankAccount(
            public_email='jane.smith@email.com', account_holder='Jane Smith',
            bank_name='Nedbank', branch_code='198765',
            branch_name='Nedbank Cape Town',
            account_number='42983756291', account_type='Savings',
            country_iso='ZA', currency_iso='ZAR',
            swift_code='NEDSZAJJ', is_primary=True,
            created_by='rep@genesis.local'
        )
        bank3 = BankAccount(
            public_email='bob.johnson@email.com', account_holder='Robert Johnson',
            bank_name='Standard Bank', branch_code='051001',
            branch_name='Standard Bank JHB',
            account_number='73829104562', account_type='Cheque',
            country_iso='ZA', currency_iso='ZAR',
            swift_code='SBZAZAJJ', is_primary=True,
            created_by='rep@genesis.local'
        )
        db.session.add_all([bank1, bank2, bank3])

        # --- Entities ---
        ent1 = Entity(
            registration_name='Acme Corporation (Pty) Ltd',
            registration_number='2015/123456/07', trading_name='Acme Corp',
            registered_type='Private Company', industry='Technology',
            country_of_incorporation='ZA', created_by='rep@genesis.local'
        )
        ent2 = Entity(
            registration_name='Global Trading Enterprises CC',
            registration_number='2018/789012/07', trading_name='Global Trading',
            registered_type='Close Corporation', industry='Import/Export',
            country_of_incorporation='ZA', created_by='rep@genesis.local'
        )
        db.session.add_all([ent1, ent2])

        db.session.commit()
        print('Database seeded successfully.')
        print('  Admin:     admin@genesis.local / admin123')
        print('  Rep:       rep@genesis.local / rep123')
        print('  Individual test@genesis.local / test123')
        print('  3 individuals, 2 entities, 3 addresses, 3 bank accounts created.')


if __name__ == '__main__':
    seed()
