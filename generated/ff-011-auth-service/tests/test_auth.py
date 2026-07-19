import pytest

from app.auth import AuthError, AuthService


@pytest.fixture
def auth_service():
    return AuthService(user_store={})


def test_register_and_login(auth_service):
    auth_service.register("alice", "s3cret")
    assert auth_service.login("alice", "s3cret") is True


def test_login_wrong_password(auth_service):
    auth_service.register("bob", "correct-horse")
    assert auth_service.login("bob", "wrong") is False


def test_login_unknown_user(auth_service):
    with pytest.raises(AuthError):
        auth_service.login("nobody", "whatever")


def test_register_duplicate_user(auth_service):
    auth_service.register("carol", "pw1")
    with pytest.raises(AuthError):
        auth_service.register("carol", "pw2")
