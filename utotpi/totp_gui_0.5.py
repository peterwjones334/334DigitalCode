import os
import sys
import json
import base64
import hashlib
import pyotp
import getpass
import qrcode
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox, QInputDialog,
    QFileDialog
)
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QPixmap
from PIL import Image
from pyzbar.pyzbar import decode


# Configuration
SECRET_STORE = Path.home() / '.totp_secrets.enc'
SALT_FILE = Path.home() / '.totp_salt'
BACKUP_FILE = Path.home() / '.totp_backup.json'
REFRESH_INTERVAL = 30  # seconds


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

        self.add_secret_button = QPushButton("Add New Secret")
        self.add_secret_button.setEnabled(False)
        self.add_secret_button.clicked.connect(self.add_new_secret)

        self.scan_qr_button = QPushButton("Scan QR Code")
        self.scan_qr_button.setEnabled(False)
        self.scan_qr_button.clicked.connect(self.scan_qr_secret)

        self.backup_button = QPushButton("Backup Secrets")
        self.backup_button.setEnabled(False)
        self.backup_button.clicked.connect(self.backup_secrets)

        self.totp_labels = []
        self.secrets = {}
        self.pin = None

        self.layout.addWidget(QLabel("PIN-Protected TOTP Generator"))
        self.layout.addWidget(self.pin_input)
        self.layout.addWidget(self.load_button)
        self.layout.addWidget(self.add_secret_button)
        self.layout.addWidget(self.scan_qr_button)
        self.layout.addWidget(self.backup_button)
        self.setLayout(self.layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh_totps)

    def load_and_show_totps(self):
        self.pin = self.pin_input.text()
        try:
            self.secrets = load_secrets(self.pin)
            self.pin_input.setEnabled(False)
            self.load_button.setEnabled(False)
            self.add_secret_button.setEnabled(True)
            self.scan_qr_button.setEnabled(True)
            self.backup_button.setEnabled(True)
            self.refresh_totps()
            self.timer.start(REFRESH_INTERVAL * 1000)
        except ValueError as e:
            QMessageBox.critical(self, "Error", str(e))

    def refresh_totps(self):
        for label in self.totp_labels:
            self.layout.removeWidget(label)
            label.deleteLater()
        self.totp_labels.clear()

        for label, secret in self.secrets.items():
            try:
                totp = pyotp.TOTP(secret)
                code = totp.now()
                code_label = QLabel(f"{label}: {code}")
                self.totp_labels.append(code_label)
                self.layout.addWidget(code_label)
            except Exception:
                error_label = QLabel(f"{label}: Invalid TOTP secret")
                self.totp_labels.append(error_label)
                self.layout.addWidget(error_label)

    def add_new_secret(self):
        label, ok1 = QInputDialog.getText(self, "New TOTP Secret", "Account Label:")
        if not ok1 or not label:
            return
        secret, ok2 = QInputDialog.getText(self, "New TOTP Secret", "Base32 Secret:")
        if not ok2 or not secret:
            return
        self.secrets[label.strip()] = secret.strip().replace(" ", "").upper()
        save_secrets(self.secrets, self.pin)
        self.refresh_totps()

    def scan_qr_secret(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select QR Code Image", "", "Image Files (*.png *.jpg *.jpeg)")
        if not file_path:
            return

        try:
            img = Image.open(file_path)
            decoded = decode(img)
            if not decoded:
                QMessageBox.warning(self, "Error", "No QR code found.")
                return

            uri = decoded[0].data.decode()
            parsed = pyotp.parse_uri(uri)
            label = parsed.name
            secret = parsed.secret
            self.secrets[label] = secret
            save_secrets(self.secrets, self.pin)
            self.refresh_totps()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to scan QR code: {e}")

    def backup_secrets(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Backup Secrets", str(BACKUP_FILE), "JSON Files (*.json)")
        if file_path:
            try:
                with open(file_path, 'w') as f:
                    json.dump(self.secrets, f, indent=4)
                QMessageBox.information(self, "Backup", "Secrets backed up successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Backup Failed", str(e))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TOTPApp()
    window.show()
    sys.exit(app.exec_())
