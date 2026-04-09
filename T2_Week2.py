"""NAMA: Kanda Rifqi Alfaz"""
"""NIM: F1D02310064"""
"""KELAS: D"""

import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                               QLineEdit, QComboBox, QPushButton, QLabel, QMessageBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

class KalkulatorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Kalkulator Sederhana")
        self.setFixedWidth(350)
        
        layout = QVBoxLayout()

        layout.addWidget(QLabel("Angka Pertama"))
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Masukkan angka...")
        layout.addWidget(self.input1)
        
        self.error1 = QLabel("⚠ Input harus berupa angka")
        self.error1.setStyleSheet("color: #e74c3c; font-size: 11px; font-weight: bold;")
        self.error1.hide()
        layout.addWidget(self.error1)

        layout.addWidget(QLabel("Operasi"))
        self.combo_op = QComboBox()
        self.combo_op.addItems(["+ Tambah", "- Kurang", "× Kali", "÷ Bagi"])
        layout.addWidget(self.combo_op)

        layout.addWidget(QLabel("Angka Kedua"))
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Masukkan angka...")
        layout.addWidget(self.input2)
        
        self.error2 = QLabel("⚠ Input harus berupa angka")
        self.error2.setStyleSheet("color: #e74c3c; font-size: 11px; font-weight: bold;")
        self.error2.hide()
        layout.addWidget(self.error2)

        btn_layout = QHBoxLayout()
        self.btn_hitung = QPushButton("Hitung (Enter)")
        self.btn_hitung.setEnabled(False)
        self.btn_clear = QPushButton("Clear (Esc)")
        self.btn_clear.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
        
        btn_layout.addWidget(self.btn_hitung)
        btn_layout.addWidget(self.btn_clear)
        layout.addLayout(btn_layout)

        self.lbl_hasil = QLabel("Hasil: —")
        self.lbl_hasil.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_hasil.setStyleSheet("""
            background-color: #f0f0f0; 
            padding: 15px; 
            border-radius: 8px; 
            font-size: 14px; 
            font-weight: bold;
            border: 1px solid #ccc;
        """)
        layout.addWidget(self.lbl_hasil)

        self.lbl_status = QLabel("⚠ Input tidak valid — tombol Hitung dinonaktifkan")
        self.lbl_status.setStyleSheet("color: #c0392b; font-size: 10px;")
        layout.addWidget(self.lbl_status)

        self.setLayout(layout)

        self.input1.textChanged.connect(self.validasi_input)
        self.input2.textChanged.connect(self.validasi_input)
        self.btn_hitung.clicked.connect(self.hitung_hasil)
        self.btn_clear.clicked.connect(self.clear_fields)

    def is_number(self, s):
        try:
            float(s)
            return True
        except ValueError:
            return False

    def validasi_input(self):
        txt1 = self.input1.text()
        txt2 = self.input2.text()

        v1_valid = self.is_number(txt1) or txt1 == ""
        if not self.is_number(txt1) and txt1 != "":
            self.input1.setStyleSheet("border: 2px solid #e74c3c; selection-background-color: #ffcccc;")
            self.error1.show()
        else:
            self.input1.setStyleSheet("")
            self.error1.hide()

        v2_valid = self.is_number(txt2) or txt2 == ""
        if not self.is_number(txt2) and txt2 != "":
            self.input2.setStyleSheet("border: 2px solid #e74c3c; selection-background-color: #ffcccc;")
            self.error2.show()
        else:
            self.input2.setStyleSheet("")
            self.error2.hide()

        siap = self.is_number(txt1) and self.is_number(txt2)
        self.btn_hitung.setEnabled(siap)
        
        if siap:
            self.lbl_status.hide()
        else:
            self.lbl_status.show()

    def hitung_hasil(self):
        num1 = float(self.input1.text())
        num2 = float(self.input2.text())
        op = self.combo_op.currentText()

        if "+ Tambah" in op: hasil = num1 + num2
        elif "- Kurang" in op: hasil = num1 - num2
        elif "× Kali" in op: hasil = num1 * num2
        elif "÷ Bagi" in op:
            hasil = num1 / num2 if num2 != 0 else "Tak Terhingga"
        
        self.lbl_hasil.setText(f"Hasil: {hasil}")

    def clear_fields(self):
        self.input1.clear()
        self.input2.clear()
        self.lbl_hasil.setText("Hasil: —")
        self.input1.setFocus()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.btn_hitung.isEnabled():
                self.hitung_hasil()
        elif event.key() == Qt.Key.Key_Escape:
            self.clear_fields()

    def closeEvent(self, event):
        msg = QMessageBox(self)
        msg.setWindowTitle("Konfirmasi")
        msg.setText("Apakah Anda ingin menutup aplikasi?")
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        msg.setDefaultButton(QMessageBox.StandardButton.No)
        
        if msg.exec() == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KalkulatorApp()
    window.show()
    sys.exit(app.exec())