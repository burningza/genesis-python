"""Backend tests for the KYC wizard."""
import re
import pytest


# ---------------------------------------------------------------------------
# Individual step
# ---------------------------------------------------------------------------

def test_wizard_hub_renders(auth_client):
    response = auth_client.get('/wizard')
    assert response.status_code == 200
    assert b'Individual' in response.data
    assert b'Entity' in response.data


def test_wizard_individual_get_renders_form(auth_client):
    response = auth_client.get('/wizard/individual')
    assert response.status_code == 200
    assert b'Individual Information' in response.data
    assert b'submit' in response.data


def test_wizard_individual_post_creates_record(auth_client):
    response = auth_client.post('/wizard/individual', data={
        'title': 'Mr',
        'initials': 'J.H.',
        'first_name': 'Jacobus',
        'last_name': 'de Wet',
        'identification_number': '8001015001085',
        'passport_number': '',
        'mobile_number': '+278****5678',
        'tax_number': '1234567890',
        'marital_status': 'Single',
        'employment_status': 'Employed',
        'born_in_za': 'y',
        'za_citizen': 'y',
        'us_citizen': '',
        'us_person': '',
        'accepted_terms': 'y',
        'action': 'save',
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Individual created' in response.data
    assert b'Error saving' not in response.data


def test_wizard_individual_post_missing_required_field_fails(auth_client):
    response = auth_client.post('/wizard/individual', data={
        'title': 'Mr',
        'first_name': '',  # required
        'last_name': 'de Wet',
        'accepted_terms': 'y',
        'action': 'save',
    })
    assert response.status_code == 200
    assert b'First name is required' in response.data


# ---------------------------------------------------------------------------
# Entity step
# ---------------------------------------------------------------------------

def test_wizard_entity_get_renders_form(auth_client):
    response = auth_client.get('/wizard/entity?regno=2015/123456/07')
    assert response.status_code == 200
    assert b'Entity Information' in response.data or b'Registered Name' in response.data


def test_wizard_entity_post_creates_record(auth_client):
    response = auth_client.post('/wizard/entity?regno=2026/000001/07', data={
        'registration_name': 'Test Entity (Pty) Ltd',
        'registration_number': '2026/000001/07',
        'trading_name': 'Test Entity',
        'registered_type': 'Private Company',
        'industry': 'Finance',
        'country_of_incorporation': 'ZA',
        'country_of_registration': 'ZA',
        'action': 'save',
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Entity created' in response.data or b'Entity updated' in response.data


# ---------------------------------------------------------------------------
# Address step
# ---------------------------------------------------------------------------

def test_wizard_address_post_creates_record(auth_client):
    response = auth_client.post('/wizard/address?email=test@genesis.local', data={
        'address_type': 'Residential',
        'line1': '42 Oak Avenue',
        'line2': 'Constantia Park',
        'suburb_area': 'Pretoria East',
        'town_city': 'Pretoria',
        'state_province': 'Gauteng',
        'postal_code': '0181',
        'country_iso': 'ZA',
        'country_of_residence': 'ZA',
        'is_primary': 'y',
        'action': 'save',
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Address saved' in response.data or b'Address updated' in response.data


# ---------------------------------------------------------------------------
# Bank account step
# ---------------------------------------------------------------------------

def test_wizard_bank_account_post_creates_record(auth_client):
    response = auth_client.post('/wizard/bank-account?email=test@genesis.local', data={
        'account_holder': 'Test User',
        'bank_name': 'First National Bank',
        'branch_name': 'Pretoria',
        'branch_code': '250655',
        'account_number': '1234567890',
        'account_type': 'Cheque',
        'country_iso': 'ZA',
        'currency_iso': 'ZAR',
        'swift_code': '',
        'is_primary': 'y',
        'action': 'save',
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Bank account saved' in response.data or b'Bank account updated' in response.data


# ---------------------------------------------------------------------------
# Signature / mandate generation
# ---------------------------------------------------------------------------

def test_wizard_signature_renders_summary(auth_client):
    auth_client.post('/wizard/individual', data={
        'title': 'Mr',
        'initials': 'J.H.',
        'first_name': 'Jacobus',
        'last_name': 'de Wet',
        'identification_number': '8001015001085',
        'mobile_number': '+278****5678',
        'tax_number': '1234567890',
        'marital_status': 'Single',
        'employment_status': 'Employed',
        'born_in_za': 'y',
        'za_citizen': 'y',
        'accepted_terms': 'y',
        'action': 'save',
    }, follow_redirects=True)

    response = auth_client.get('/wizard/signature?email=test@genesis.local&mandate=ccm')
    assert response.status_code == 200
    assert b'Signatory' in response.data or b'ccm' in response.data.lower()
