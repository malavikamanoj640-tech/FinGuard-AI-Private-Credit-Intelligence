import io
import re
from werkzeug.datastructures import FileStorage

from app import app, valid_document_stream


def test_login_page_renders_csrf_token():
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.get("/login")
    assert response.status_code == 200
    assert b"csrf_token" in response.data


def test_login_post_without_csrf_is_rejected():
    app.config.update(TESTING=True)
    client = app.test_client()
    response = client.post("/login", data={"username": "officer", "password": "not-a-password"})
    assert response.status_code == 400


def test_valid_pdf_signature_is_accepted():
    upload = FileStorage(stream=io.BytesIO(b"%PDF-1.7\nexample"), filename="sample.pdf")
    assert valid_document_stream(upload) is True


def test_mismatched_file_signature_is_rejected():
    upload = FileStorage(stream=io.BytesIO(b"not a pdf file"), filename="sample.pdf")
    assert valid_document_stream(upload) is False


def test_unsupported_extension_is_rejected():
    upload = FileStorage(stream=io.BytesIO(b"MZ executable"), filename="sample.exe")
    assert valid_document_stream(upload) is False


def test_session_and_debug_defaults_are_safe():
    assert app.config["SESSION_COOKIE_HTTPONLY"] is True
    assert app.config["SESSION_COOKIE_SAMESITE"] == "Lax"
    assert app.config.get("DEBUG") is not True
