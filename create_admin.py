"""Usage: python create_admin.py <username> <email> <password>"""
import sys
from app import app, db
from app.models import User

if len(sys.argv) != 4:
    sys.exit(__doc__)
username, email, password = sys.argv[1:]
with app.app_context():
    db.create_all()
    user = User.query.filter_by(email=email).first() or User(username=username, email=email)
    user.is_admin = True
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    print(f"Admin ready: {email}")
