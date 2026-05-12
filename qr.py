import pyqrcode
import io
from flask import Blueprint, send_file
from models import URL

bp = Blueprint('qr', __name__)

@bp.route('/qr/<code>')
def generate_qr(code):
    url = URL.query.filter_by(short=code).first_or_404()
    qr = pyqrcode.create(url.original)
    buffer = io.BytesIO()
    qr.png(buffer, scale=6)
    buffer.seek(0)
    return send_file(buffer, mimetype='image/png')
