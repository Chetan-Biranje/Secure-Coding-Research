"""Educational JWT validation example; requires PyJWT with cryptography.
Not a complete authorization policy. Example has not been integration tested.
"""
import jwt


def validate_access_token(token, trusted_public_key):
    try:
        claims = jwt.decode(token, trusted_public_key, algorithms=['RS256'],
                            issuer='https://identity.example', audience='document-api',
                            options={'require': ['exp', 'iss', 'aud', 'sub']})
    except jwt.InvalidTokenError:
        return None
    subject = claims.get('sub')
    return claims if isinstance(subject, str) and subject else None
