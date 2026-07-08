from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user
from datetime import datetime, timezone

home_bp = Blueprint('home', __name__, template_folder='../templates')


@home_bp.route('/')
def index():
    # Redirect authenticated users to wizard, others to login
    if current_user.is_authenticated:
        return redirect(url_for('wizard.index'))
    return render_template('home/index.html')


@home_bp.route('/home')
def home():
    return render_template('home/index.html')

@home_bp.route('/home/about')
def about():
    return render_template('home/about.html')

@home_bp.route('/home/contact')
def contact():
    return render_template('home/contact.html')

@home_bp.route('/home/privacy')
def privacy():
    return render_template('home/privacy.html')

@home_bp.route('/home/terms')
def terms():
    return render_template('home/terms.html')

@home_bp.route('/home/fsp')
def financial_services_provider():
    return render_template('home/fsp.html')

@home_bp.route('/home/popi')
def popi():
    return render_template('home/popi.html')

@home_bp.route('/home/gdpr')
def gdpr():
    return render_template('home/gdpr.html')

@home_bp.route('/home/legal')
def legal():
    return render_template('home/legal.html')

@home_bp.route('/home/fraud')
def fraud():
    return render_template('home/fraud.html')

@home_bp.route('/home/getting-started')
def getting_started():
    return render_template('home/getting_started.html')

@home_bp.route('/home/crypto')
def cryptocurrency():
    return render_template('home/cryptocurrency.html')

@home_bp.route('/home/data-processing')
def data_processing():
    return render_template('home/data_processing.html')

@home_bp.route('/home/data-integration')
def data_integration():
    return render_template('home/data_integration.html')

@home_bp.route('/home/email-disclaimer')
def email_disclaimer():
    return render_template('home/email_disclaimer.html')

@home_bp.route('/home/fais')
def fais():
    return render_template('home/fais.html')

@home_bp.route('/home/terms-of-use')
def terms_of_use():
    return render_template('home/terms_of_use.html')

@home_bp.route('/home/sitemap')
def sitemap():
    return render_template('home/sitemap.html')


@home_bp.context_processor
def inject_now():
    return {'now': datetime.now(timezone.utc)}
