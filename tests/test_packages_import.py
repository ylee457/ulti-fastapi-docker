
# note: make sure you run poetry install to install the packages before running these tests

def test_import_from_root():
    from utils.fernet_crypto import generate_key
    assert generate_key is not None

def test_import_from_package():
    from utils.fernet_crypto import decrypt_message
    assert decrypt_message is not None

def test_import_package_utils():
    import utils
    assert utils.__utils_version__ is not None
    assert utils.__utils_version__ == "1.0.0"