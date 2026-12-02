import os
import sys
import json
import base64
import hashlib
import pyotp
import getpass
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox
)


SECRET_STORE = Path.home() / '.totp_secrets.enc'
SALT_FILE = Path.home() / '.totp_salt'


def derive_key(pin: str, salt: bytes) -> bytes:
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(pin.encode()))


def load_salt() -> bytes:
    if not SALT_FILE.exists():
        salt = os.urandom(16)
        SALT_FILE.write_bytes(salt)
        return salt
    return SALT_FILE.read_bytes()


def load_secrets(pin: str) -> dict:
    if not SECRET_STORE.exists():
        return {}
    try:
        salt = load_salt()
        key = derive_key(pin, salt)
        f = Fernet(key)
        decrypted = f.decrypt(SECRET_STORE.read_bytes())
        return json.loads(decrypted.decode())
    except (InvalidToken, json.JSONDecodeError):
        raise ValueError("Incorrect PIN or corrupted secret file.")


def save_secrets(secrets: dict, pin: str):
    salt = load_salt()
    key = derive_key(pin, salt)
    f = Fernet(key)
    encrypted = f.encrypt(json.dumps(secrets).encode())
    SECRET_STORE.write_bytes(encrypted)


class TOTPApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TOTP Generator")
        self.layout = QVBoxLayout()
        self.pin_input = QLineEdit()
        self.pin_input.setEchoMode(QLineEdit.Password)
        self.pin_input.setPlaceholderText("Enter PIN")
        self.load_button = QPushButton("Unlock Secrets")
        self.load_button.clicked.connect(self.load_and_show_totps)

        self.totp_labels = []

        self.layout.addWidget(QLabel("PIN-Protected TOTP Generator"))
        self.layout.addWidget(self.pin_input)
        self.layout.addWidget(self.load_button)
        self.setLayout(self.layout)

    def load_and_show_totps(self):
        pin = self.pin_input.text()
        try:
            secrets = load_secrets(pin)
            self.show_totps(secrets)
        except ValueError as e:
            QMessageBox.critical(self, "Error", str(e))

    def show_totps(self, secrets: dict):
        for label in self.totp_labels:
            self.layout.removeWidget(label)
            label.deleteLater()
        self.totp_labels.clear()

        for label, secret in secrets.items():
            totp = pyotp.TOTP(secret)
            code = totp.now()
            code_label = QLabel(f"{label}: {code}")
            self.totp_labels.append(code_label)
            self.layout.addWidget(code_label)


def first_time_setup():
    print("First-time setup: Add a new TOTP secret.")
    label = input("Account label (e.g., GitHub): ").strip()
    secret = input("Base32 Secret: ").strip()
    pin = getpass.getpass("Set repository PIN: ")
    confirm = getpass.getpass("Confirm PIN: ")
    if pin != confirm:
        print("PINs do not match.")
        return
    save_secrets({label: secret}, pin)
    print("Secret saved. Launching app...")


if __name__ == '__main__':
    if '--setup' in sys.argv:
        first_time_setup()
        sys.exit(0)

    app = QApplication(sys.argv)
    window = TOTPApp()
    window.show()
    sys.exit(app.exec_())

