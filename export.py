import csv
import io
from flask import Blueprint, Response
from models import URL
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('export', __name__)

@bp.route('/export/csv')
@jwt_required()
def export_csv():
    user_id = get_jwt_identity()
    urls = URL.query.filter_by(user_id=user_id).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Short Code', 'Original URL', 'Clicks', 'Created At'])
    for url in urls:
        writer.writerow([url.short, url.original, url.clicks, url.created_at])
    return Response(output.getvalue(), mimetype='text/csv',
                    headers={'Content-Disposition': 'attachment; filename=urls.csv'})
