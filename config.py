import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-me-in-production')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(BASE_DIR, 'genesis.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    VAULT_PATH = os.environ.get('VAULT_PATH', os.path.join(BASE_DIR, 'vault'))
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'jpg', 'jpeg', 'png'}
    WTF_CSRF_ENABLED = True
    PARTNER_NAME = os.environ.get('PARTNER_NAME', 'RS ANDERSON TREASURY (PTY) LTD')
    PARTNER_REG_NO = os.environ.get('PARTNER_REG_NO', '2007/019041/07')
    PARTNER_KI_NAME = os.environ.get('PARTNER_KI_NAME', 'JACOBUS JOHANNES DE WET')
    PARTNER_FSP_NO = os.environ.get('PARTNER_FSP_NO', 'FSP NO 45001')


class DevConfig(Config):
    DEBUG = True
    WTF_CSRF_ENABLED = os.environ.get('WTF_CSRF_ENABLED', 'true').lower() != 'false'


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


class ProdConfig(Config):
    DEBUG = False


config_map = {
    'dev': DevConfig,
    'test': TestConfig,
    'prod': ProdConfig,
}
