import random
import string
import validators
from app import db
from models import URL, Click
from datetime import datetime

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(chars, k=length))
        if not URL.query.filter_by(short=code).first():
            return code

def shorten_url(original, custom_code=None, user_id=None, expires_at=None):
    if not validators.url(original):
        raise ValueError('Invalid URL')
    existing = URL.query.filter_by(original=original).first()
    if existing:
        return existing
    short = custom_code if custom_code else generate_short_code()
    if custom_code and URL.query.filter_by(short=custom_code).first():
        raise ValueError('Custom code already taken')
    url = URL(original=original, short=short, user_id=user_id, expires_at=expires_at)
    db.session.add(url)
    db.session.commit()
    return url

def record_click(url, request):
    url.clicks += 1
    click = Click(
        url_id=url.id,
        ip_address=request.remote_addr,
        user_agent=request.user_agent.string,
        referrer=request.referrer
    )
    db.session.add(click)
    db.session.commit()
