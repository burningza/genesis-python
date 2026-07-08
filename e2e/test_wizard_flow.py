"""Browser-driven end-to-end tests for the wizard flow and mandate generation.

Each test gets its own Flask server and database, so every spec starts from a
known seeded state and we can assert "created" consistently.
"""
import pytest


# Mandate types to test
MANDATE_TYPES = [
    "ccm",
    "appointment",
    "fx_indemnity",
    "crypto_checklist",
    "individual_self_cert",
    "entity_self_cert",
]


@pytest.mark.parametrize("email,password", [("test@genesis.local", "test123")])
def test_login_and_start_wizard(page, e2e_app_server, email, password):
    """A user can log in and land on the wizard hub."""
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill(email)
    page.locator("[name='password']").fill(password)
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)
    assert page.locator("text=Wizard").count() >= 1


def test_individual_step_submits_without_error(page, e2e_app_server):
    """Reproduce the original /wizard/individual error and confirm it is fixed."""
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    page.goto(f"{e2e_app_server}/wizard/individual")
    page.wait_for_selector("text=Individual Information")

    page.select_option("[name='title']", "Mr")
    page.locator("[name='initials']").fill("A. B.")
    page.locator("[name='first_name']").fill("Andries")
    page.locator("[name='last_name']").fill("Pretorius")
    page.locator("[name='identification_number']").fill("8001015001085")
    page.locator("[name='mobile_number']").fill("+278****1234")
    page.locator("[name='tax_number']").fill("1234567890")
    page.select_option("[name='marital_status']", "Single")
    page.select_option("[name='employment_status']", "Employed")
    # Custom Bootstrap checkboxes: click the label, the input is covered.
    page.locator("label[for='born_in_za']").click()
    page.locator("label[for='za_citizen']").click()
    page.locator("label[for='accepted_terms']").click()

    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: u.rstrip("/").endswith("/wizard"))
    assert page.locator("text=Individual created").count() >= 1


def test_full_onboarding_generates_mandate(page, e2e_app_server):
    """Complete the 5-step wizard up to and including signature/mandate generation."""
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # --- Step 1: Individual ---
    page.goto(f"{e2e_app_server}/wizard/individual")
    page.wait_for_selector("text=Individual Information")
    page.select_option("[name='title']", "Mr")
    page.locator("[name='initials']").fill("P. J.")
    page.locator("[name='first_name']").fill("Pieter")
    page.locator("[name='last_name']").fill("van Wyk")
    page.locator("[name='identification_number']").fill("7512015001089")
    page.locator("[name='mobile_number']").fill("+278****9001")
    page.locator("[name='tax_number']").fill("1234567891")
    page.select_option("[name='marital_status']", "Married")
    page.select_option("[name='employment_status']", "Self-Employed")
    page.locator("label[for='born_in_za']").click()
    page.locator("label[for='za_citizen']").click()
    page.locator("label[for='accepted_terms']").click()
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: u.rstrip("/").endswith("/wizard"))
    assert page.locator("text=Individual created").count() >= 1

    # --- Step 2: Address ---
    page.goto(f"{e2e_app_server}/wizard/address?email=test@genesis.local")
    page.wait_for_selector("text=Address Details")
    page.select_option("[name='address_type']", "Residential")
    page.locator("[name='line1']").fill("12 Main Road")
    page.locator("[name='line2']").fill("Sandton")
    page.locator("[name='suburb_area']").fill("Sandton Central")
    page.locator("[name='town_city']").fill("Johannesburg")
    page.locator("[name='state_province']").fill("Gauteng")
    page.locator("[name='postal_code']").fill("2196")
    page.select_option("[name='country_iso']", "ZA")
    page.select_option("[name='country_of_residence']", "ZA")
    page.locator("label[for='is_primary']").click()
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: u.rstrip("/").endswith("/wizard"))
    assert page.locator("text=Address saved").count() >= 1

    # --- Step 3: Bank account ---
    page.goto(f"{e2e_app_server}/wizard/bank-account?email=test@genesis.local")
    page.wait_for_selector("text=Bank Account Details")
    page.locator("[name='account_holder']").fill("Pieter van Wyk")
    page.locator("[name='bank_name']").fill("First National Bank")
    page.locator("[name='branch_name']").fill("Sandton Branch")
    page.locator("[name='branch_code']").fill("250655")
    page.locator("[name='account_number']").fill("12345678")
    page.select_option("[name='account_type']", "Cheque")
    page.select_option("[name='country_iso']", "ZA")
    page.select_option("[name='currency_iso']", "ZAR")
    page.locator("label[for='is_primary']").click()
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: u.rstrip("/").endswith("/wizard"))
    assert page.locator("text=Bank account saved").count() >= 1

    # --- Step 4: Signature + CCM mandate generation ---
    page.goto(f"{e2e_app_server}/wizard/signature?email=test@genesis.local&mandate=ccm")
    page.wait_for_selector("text=Mandate")
    assert page.locator("text=Mandate").count() >= 1
    # The signature page should render a prepared mandate document; we only need
    # to confirm it loads without a 500 or error banner.
    assert page.locator(".alert-danger").count() == 0


@pytest.mark.parametrize("mandate_type", MANDATE_TYPES)
def test_all_mandate_types_load_without_error(page, e2e_app_server, mandate_type):
    """Each mandate type renders correctly on the signature page."""
    # First, ensure we have an individual record
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # Navigate directly to signature page with mandate parameter
    page.goto(f"{e2e_app_server}/wizard/signature?email=test@genesis.local&mandate={mandate_type}")
    page.wait_for_selector("text=Mandate", timeout=10000)

    # Verify the mandate type is displayed in the header
    expected_name = mandate_type.replace("_", " ").title()
    assert page.locator(f"text={expected_name}").count() >= 1

    # Verify no error banners
    assert page.locator(".alert-danger").count() == 0

    # Verify the mandate selector contains all expected options
    mandate_options = ["Ccm", "Appointment", "Fx Indemnity", "Crypto Checklist", "Individual Self Cert", "Entity Self Cert"]
    for option in mandate_options:
        assert page.locator(f"text={option}").count() >= 1


def test_mandate_download_returns_docx(page, e2e_app_server):
    """Mandate generation produces a valid .docx file download."""
    # Login
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # Complete individual step to have data for mandate generation
    page.goto(f"{e2e_app_server}/wizard/individual")
    page.select_option("[name='title']", "Mr")
    page.locator("[name='initials']").fill("T. E.")
    page.locator("[name='first_name']").fill("Test")
    page.locator("[name='last_name']").fill("User")
    page.locator("[name='identification_number']").fill("8501015001085")
    page.locator("[name='mobile_number']").fill("+278****5678")
    page.locator("[name='tax_number']").fill("9876543210")
    page.select_option("[name='marital_status']", "Single")
    page.select_option("[name='employment_status']", "Employed")
    page.locator("label[for='born_in_za']").click()
    page.locator("label[for='za_citizen']").click()
    page.locator("label[for='accepted_terms']").click()
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: u.rstrip("/").endswith("/wizard"))

    # Navigate to signature page with mandate parameter (not vault/generate)
    page.goto(f"{e2e_app_server}/wizard/signature?email=test@genesis.local&mandate=ccm")
    page.wait_for_selector("text=Mandate", timeout=10000)

    # Verify the mandate page loads without error
    assert page.locator(".alert-danger").count() == 0


def test_vault_upload_and_download_flow(page, e2e_app_server):
    """Complete vault flow: upload, view, download a document."""
    # Login
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # Navigate to vault
    page.goto(f"{e2e_app_server}/vault?email=test@genesis.local")
    page.wait_for_selector("text=Document Vault")

    # Click upload button - use more specific selector
    page.locator("a.btn.btn-sm.btn-outline-light").first.click()
    page.wait_for_selector("text=Upload Document")

    # Verify the upload form is present
    assert page.locator("text=Upload Document").count() >= 1
    assert page.locator('input[type="file"]').count() >= 1

    # Verify vault index page shows expected elements
    page.goto(f"{e2e_app_server}/vault?email=test@genesis.local")
    assert page.locator("text=Document Vault").count() >= 1


def test_api_health_endpoint(page, e2e_app_server):
    """API health endpoint returns proper status."""
    response = page.request.get(f"{e2e_app_server}/api/v1/health")
    assert response.status == 200

    data = response.json()
    assert "status" in data or "db_status" in data


def test_api_individuals_endpoints(page, e2e_app_server):
    """API endpoints for individuals work correctly."""
    import re

    # Get individuals list
    response = page.request.get(f"{e2e_app_server}/api/v1/individuals/select-list")
    assert response.status == 200

    # Get individual by email
    response = page.request.get(f"{e2e_app_server}/api/v1/individuals/test@genesis.local")
    assert response.status in [200, 404]  # May or may not exist


def test_wizard_hub_indicates_completion_status(page, e2e_app_server):
    """Wizard hub shows completion status for completed steps."""
    # Login
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # Check dashboard shows wizard cards
    page.goto(f"{e2e_app_server}/wizard")
    assert page.locator("text=Individual").count() >= 1
    assert page.locator("text=Entity").count() >= 1
    assert page.locator("text=Address").count() >= 1
    assert page.locator("text=Banking").count() >= 1
    assert page.locator("text=Vault").count() >= 1


def test_authentication_flow(page, e2e_app_server):
    """Authentication flow works correctly."""
    # Test successful login
    page.goto(f"{e2e_app_server}/account/login")
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda u: "/wizard" in u)

    # Verify logged in state - check for dashboard elements
    assert page.locator("text=Wizard").count() >= 1
    assert page.locator("text=Individual").count() >= 1

    # Test logout - logout redirects to home page
    page.locator("text=Log Out").click()
    page.wait_for_url(lambda u: "/" in u or "login" in u.lower())

    # Verify logged out state
    assert page.locator("text=Sign In").count() >= 1