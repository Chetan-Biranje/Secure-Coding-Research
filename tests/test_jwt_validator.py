"""Local tests with ephemeral keys. Requires PyJWT[crypto]."""
import importlib.util
from pathlib import Path
import time
import unittest
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

spec = importlib.util.spec_from_file_location('validator', Path(__file__).resolve().parents[1] / 'examples' / 'jwt_validator.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ValidatorTests(unittest.TestCase):
    def test_policy(self):
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        claims = {'iss':'https://identity.example','aud':'document-api','sub':'fictional-user','exp':int(time.time())+60}
        for changes, expected in [({}, True), ({'aud':'other'}, False), ({'exp':1}, False), ({'iss':'https://other.example'}, False)]:
            token = jwt.encode(dict(claims, **changes), key, algorithm='RS256')
            self.assertEqual(module.validate_access_token(token, key.public_key()) is not None, expected)
