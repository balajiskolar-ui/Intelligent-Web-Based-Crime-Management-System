import os
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from flask_caching import Cache

# Static files live in public/static (Vercel serves public/ from its CDN; Flask serves it locally)
app = Flask(__name__, static_folder='../public/static')


def _database_url():
    fallback = 'sqlite:////tmp/site.db' if os.environ.get('VERCEL') else 'sqlite:///site.db'
    url = os.environ.get('DATABASE_URL') or os.environ.get('POSTGRES_URL')
    if not url:
        return fallback  # on Vercel this is temporary storage, wiped on cold start
    url = url.replace('postgres://', 'postgresql://', 1)
    if not url.startswith('postgresql://'):
        print('Ignoring unsupported database URL; using temporary SQLite instead.')
        return fallback
    try:
        import psycopg2  # noqa: F401
    except ImportError:
        print('psycopg2 is not installed; using temporary SQLite instead.')
        return fallback
    parts = urlsplit(url)  # drop provider-specific params that psycopg2 rejects (e.g. supa=...)
    query = [(k, v) for k, v in parse_qsl(parts.query) if k != 'supa']
    return urlunsplit(parts._replace(query=urlencode(query)))


app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-me')
app.config['SQLALCHEMY_DATABASE_URI'] = _database_url()
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_pre_ping': True}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Email (status-update emails). Set MAIL_USERNAME / MAIL_PASSWORD (Gmail app password) as environment variables.
app.config['MAIL_SERVER'] = 'smtp.googlemail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME', 'your_email@gmail.com')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD', 'your_google_app_password')

app.config['CACHE_TYPE'] = 'simple'

db = SQLAlchemy(app)
login_manager = LoginManager(app)
mail = Mail(app)
cache = Cache(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

from app import routes  # noqa: E402  (imported last to avoid circular imports)


def _bootstrap():
    """Create tables on startup; optionally create an admin from ADMIN_EMAIL / ADMIN_PASSWORD."""
    from app.models import User
    with app.app_context():
        try:
            db.create_all()
            email, password = os.environ.get('ADMIN_EMAIL'), os.environ.get('ADMIN_PASSWORD')
            if email and password and not User.query.filter_by(email=email).first():
                admin = User(username=os.environ.get('ADMIN_USERNAME', 'admin'), email=email, is_admin=True)
                admin.set_password(password)
                db.session.add(admin)
                db.session.commit()
        except Exception as exc:
            db.session.rollback()
            app.logger.error('Database setup failed: %s', exc)


_bootstrap()
