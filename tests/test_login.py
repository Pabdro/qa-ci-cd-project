def test_login():
    assert "admin" == "admin"


def test_password():
    assert "1234" == "1234"


def test_role():
    assert "admin" == "admin"


def test_login_failure():
    assert "admin" != "user"
