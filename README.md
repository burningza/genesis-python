# Genesis Python Port

**OrionIntel.Genesis** — ported from .NET/Azure to Python/Flask.

Regulatory onboarding platform for South African financial services. Manages individual/entity KYC wizard, document vault, and mandate generation (CCM, FATCA/CRS self-cert, FX indemnity, crypto checklist, RSAT appointment).

---

## Quick Start

### Docker (recommended)

```bash
git clone https://github.com/burningza/genesis-python.git
cd genesis-python
docker compose up -d
# App: http://localhost:5000
# Seeded: admin@genesis.local / admin123
```

### Local

```bash
cd genesis-python
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask db upgrade && python seed.py
python manage.py run
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Web | Flask 3, Flask-Login, Flask-WTF, Flask-Migrate |
| Database | SQLite via SQLAlchemy |
| Templates | Jinja2, Bootstrap 4 (CDN), FontAwesome |
| Documents | python-docx |
| Testing | pytest 7.4 |

**Original .NET dependencies eliminated:** Azure Table Storage, Azure Blob Storage, Azure AD, Azure Functions, OpenXML SDK, Microsoft.Graph.

---

## Architecture

```
routes/       — HTTP handlers (home, account, wizard, vault, api_v1)
services/     — Business logic (individual, entity, address, bank_account, mandates)
models/       — SQLAlchemy models (user_account, individual, entity, address, bank_account, vault_item)
forms/        — WTForms classes (IndividualForm, EntityForm, AddressForm, BankAccountForm, VaultUploadForm)
templates/    — Jinja2 templates
static/       — CSS, JS
```

All service classes follow a static-method pattern (no class state) for testability.

---

## Routes

| Blueprint | Path | Description |
|---|---|---|
| home | `/` | Landing page |
| home | `/about`, `/contact`, `/privacy`, etc. | 18 static pages |
| account | `/account/login`, `/account/logout`, `/account/profile`, `/account/roles` | Auth |
| wizard | `/wizard` | Wizard hub (completion status) |
| wizard | `/wizard/individual` | Individual KYC |
| wizard | `/wizard/entity` | Entity KYC |
| wizard | `/wizard/address` | Address details |
| wizard | `/wizard/bank_account` | Bank account |
| wizard | `/wizard/signature` | Digital signature |
| wizard | `/wizard/vault` | Document vault |
| vault | `/vault` | Vault index with type filter |
| vault | `/vault/upload` | Upload documents |
| vault | `/vault/generate` | Generate mandate from vault |
| api_v1 | `/api/v1/*` | REST API |

---

## API Reference

All endpoints require authentication unless noted.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | DB status, uptime, version |
| GET | `/api/v1/individuals/<email>` | Get individual |
| GET | `/api/v1/individuals/user-id/<email>` | Get user ID |
| POST | `/api/v1/individuals` | Create individual |
| PUT | `/api/v1/individuals/<row_key>` | Update individual |
| GET | `/api/v1/individuals/select-list` | All individuals |
| GET | `/api/v1/entities` | List entities |
| GET | `/api/v1/entities/id/<regno>` | Get entity by reg number |
| GET | `/api/v1/entities/name/<regno>` | Get entity name |
| POST | `/api/v1/entities` | Create entity |
| PUT | `/api/v1/entities/<row_key>` | Update entity |
| GET | `/api/v1/addresses/primary?email=` | Primary address |
| GET | `/api/v1/addresses?email=` | All addresses |
| POST | `/api/v1/addresses` | Create address |
| PUT | `/api/v1/addresses/<row_key>` | Update address |
| GET | `/api/v1/bank-accounts/primary?email=` | Primary bank account |
| GET | `/api/v1/bank-accounts?email=` | All bank accounts |
| POST | `/api/v1/bank-accounts` | Create bank account |
| PUT | `/api/v1/bank-accounts/<row_key>` | Update bank account |
| GET | `/api/v1/mandates/<name>` | Stream mandate docx |
| GET | `/api/v1/vault` | List vault items |
| GET | `/api/v1/vault/<row_key>/download` | Download file |
| GET | `/api/v1/wizard/completion` | Wizard step completion |

Mandate types: `appointment`, `ccm`, `self_certification`, `entity_self_cert`, `fx_indemnity`, `crypto_checklist`

---

## Mandate Generators

6 generators in `services/mandates/`:

- **appointment** — RSAT Appointment of Agent
- **ccm** — Client Investment Mandate
- **self_certification** — Investec Individual FATCA/CRS Self-Certification
- **entity_self_cert** — Investec Entity FATCA/CRS Self-Certification
- **fx_indemnity** — Investec FX Declaration (SDA/FIA)
- **crypto_checklist** — RSAT Crypto Loan Relationship Checklist

Each generator reads a `.docx` template and substitutes fields via `python-docx`.

---

## Development

```bash
# Run tests
python -m pytest tests/ -v

# Run app locally
python manage.py run --host 0.0.0.0 --port 5000

# DB migration
flask db migrate -m "description" && flask db upgrade

# Seed data (admin, rep, test users + sample entities)
python seed.py

# View logs
docker compose logs -f flask
```

---

## File Structure

```
genesis-python/
├── app.py                  — Flask app factory
├── config.py               — Config (dev/prod/test)
├── manage.py               — CLI (db migrate/upgrade, run)
├── seed.py                 — Seed script
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── routes/
│   ├── home.py             — 18 static pages
│   ├── account.py          — login/logout/profile/roles
│   ├── wizard.py           — KYC wizard (5 steps + vault)
│   ├── vault.py            — document vault
│   └── api_v1.py           — REST API
├── services/
│   ├── individual_service.py
│   ├── entity_service.py
│   ├── address_service.py
│   ├── bank_account_service.py
│   ├── vault_service.py
│   └── mandates/
│       ├── base.py         — MandateGenerator ABC
│       ├── factory.py      — MandateFactory
│       ├── appointment.py
│       ├── ccm.py
│       ├── self_certification.py
│       ├── entity_self_cert.py
│       ├── fx_indemnity.py
│       └── crypto_checklist.py
├── models/
│   ├── user_account.py
│   ├── individual.py
│   ├── entity.py
│   ├── address.py
│   ├── bank_account.py
│   └── vault_item.py
├── forms/
│   └── __init__.py         — WTForms classes
├── templates/
│   ├── base.html
│   ├── home/               — 18 static page templates
│   ├── account/            — login, profile, roles
│   ├── wizard/             — 7 wizard templates
│   ├── vault/               — index, upload, generate
│   ├── docx/                — 11 .docx mandate templates
│   └── errors/              — 404, 403, 500
├── static/
│   ├── css/site.css
│   └── js/site.js
├── migrations/
│   └── versions/
├── tests/
│   ├── conftest.py
│   ├── test_home.py
│   ├── test_auth.py
│   └── test_api.py
└── vault/                  — uploaded documents (gitignored)
```

**99 files total. 39 tests passing (24 unit tests + 15 E2E tests).**

**E2E Coverage:**
- Full 5-step wizard onboarding flow
- All 6 mandate types (CCM, Appointment, FX Indemnity, Crypto Checklist, Individual Self-Cert, Entity Self-Cert)
- Vault upload/download flow
- Authentication flow
- API endpoints

---

## Seed Accounts

| Email | Password | Role |
|---|---|---|
| admin@genesis.local | admin123 | Administrator |
| rep@genesis.local | rep123 | Representative |
| test@genesis.local | test123 | Individual |

---

## Status

All 8 phases complete:

- Phase 1 — Scaffold (Flask, SQLAlchemy, Migrate, Docker)
- Phase 2 — Frontend (base templates, static assets, error pages)
- Phase 3 — Auth (Flask-Login, login/logout/profile/roles)
- Phase 4 — Static Pages (18 routes)
- Phase 5 — Wizard (5-step KYC with WTForms, progress stepper, signature)
- Phase 6 — Vault (upload, type filter, delete, generate mandate)
- Phase 7 — Mandates (6 generators, 11 docx templates)
- Phase 8 — REST API (full /api/v1 endpoint coverage)