# JWT lab setup

Use a local virtual environment: `python -m venv .venv`, activate it, then install `PyJWT[crypto]` from a trusted package index. Review and pin dependencies for reproducible use. Run `python -m unittest discover -s tests -p test_jwt_validator.py`. The example uses a fictional issuer and ephemeral test keys; never use production tokens. Token validation does not replace resource authorization. Tests are not yet verified.
