from app.core.security import hash_password, verify_password, create_access_token, decode_access_token


def test_password_hash_round_trip():
    raw = "test-password-very-long"
    hashed = hash_password(raw)
    assert hashed != raw
    assert verify_password(raw, hashed)
    assert not verify_password("wrong-password", hashed)


def test_access_token_contains_subject_and_tenant():
    token = create_access_token("user-123", "tenant-456")
    payload = decode_access_token(token)
    assert payload["sub"] == "user-123"
    assert payload["tenant_id"] == "tenant-456"
