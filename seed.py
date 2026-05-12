from app import create_app, db
from models import URL, User, Click
from shortener import shorten_url

app = create_app()

with app.app_context():
    db.create_all()
    user = User(username='admin', email='admin@example.com')
    user.set_password('admin123')
    db.session.add(user)
    db.session.commit()
    shorten_url('https://github.com', custom_code='github', user_id=user.id)
    shorten_url('https://google.com', custom_code='google', user_id=user.id)
    print('Seed data created')
