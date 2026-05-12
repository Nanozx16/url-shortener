import unittest
from app import create_app, db
from models import URL

class TestShortener(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()

    def test_shorten_valid_url(self):
        res = self.client.post('/shorten', json={'url': 'https://example.com'})
        self.assertEqual(res.status_code, 201)
        self.assertIn('short', res.get_json())

    def test_shorten_invalid_url(self):
        res = self.client.post('/shorten', json={'url': 'not-a-url'})
        self.assertEqual(res.status_code, 400)

    def test_redirect(self):
        res = self.client.post('/shorten', json={'url': 'https://example.com'})
        code = res.get_json()['short']
        res2 = self.client.get(f'/{code}')
        self.assertEqual(res2.status_code, 302)

if __name__ == '__main__':
    unittest.main()
