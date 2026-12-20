import os

import pytest


@pytest.fixture(scope="session")
def login_user_name():
    return os.environ.get("LN", "")


@pytest.fixture(scope="session")
def login_password():
    return os.environ.get("PW", "")
