import sys
import random
import string
import sqlite3

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QCheckBox
)

# ---------------- DATABASE ----------------

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

try:
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "1234")
    )
except:
    pass

conn.commit()

# ---------------- PASSWORD WINDOW ----------------

class PasswordWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Güçlü Şifre Kontrol Sistemi"
        )

        self.setFixedSize(400, 300)

        layout = QVBoxLayout()

        self.password_box = QLineEdit()
        self.password_box.setReadOnly(True)

        layout.addWidget(self.password_box)

        self.upper = QCheckBox("Büyük Harf")
        self.lower = QCheckBox("Küçük Harf")
        self.number = QCheckBox("Rakam")
        self.symbol = QCheckBox("Sembol")

        self.upper.stateChanged.connect(self.generate_password)
        self.lower.stateChanged.connect(self.generate_password)
        self.number.stateChanged.connect(self.generate_password)
        self.symbol.stateChanged.connect(self.generate_password)

        layout.addWidget(self.upper)
        layout.addWidget(self.lower)
        layout.addWidget(self.number)
        layout.addWidget(self.symbol)

        self.copy_btn = QPushButton("KOPYALA")
        self.copy_btn.clicked.connect(self.copy_password)

        layout.addWidget(self.copy_btn)

        self.setLayout(layout)

    def generate_password(self):

        chars = ""

        if self.upper.isChecked():
            chars += string.ascii_uppercase

        if self.lower.isChecked():
            chars += string.ascii_lowercase

        if self.number.isChecked():
            chars += string.digits

        if self.symbol.isChecked():
            chars += string.punctuation

        if chars == "":
            self.password_box.setText("")
            return

        password = "".join(
            random.choice(chars)
            for _ in range(12)
        )

        self.password_box.setText(password)

    def copy_password(self):

        text = self.password_box.text()

        if text == "":
            return

        clipboard = QApplication.clipboard()
        clipboard.setText(text)

        QMessageBox.information(
            self,
            "Bilgi",
            "Parola kopyalandı."
        )

# ---------------- LOGIN WINDOW ----------------

class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Giriş")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout()

        self.username = QLineEdit()
        self.username.setPlaceholderText(
            "Kullanıcı Adı"
        )

        self.password = QLineEdit()
        self.password.setPlaceholderText(
            "Şifre"
        )

        self.password.setEchoMode(
            QLineEdit.Password
        )

        self.login_btn = QPushButton(
            "Giriş Yap"
        )

        self.login_btn.clicked.connect(
            self.login
        )

        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.login_btn)

        self.setLayout(layout)

    def login(self):

        username = self.username.text()
        password = self.password.text()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        if user:

            self.window = PasswordWindow()
            self.window.show()

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Hata",
                "Kullanıcı Adı / Parola bulunmamaktadır"
            )

# ---------------- MAIN ----------------

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())