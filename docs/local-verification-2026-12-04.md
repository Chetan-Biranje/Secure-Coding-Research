# Local verification — 2026-12-04

A locally reconstructed equivalent of the uploaded JWT example was executed using PyJWT 2.13.0 and ephemeral RSA keys. Four checks passed: valid claims, incorrect audience, expired token and incorrect issuer. This is not GitHub CI or production integration verification. Token type enforcement, key rotation and resource authorization remain outside the sample.
