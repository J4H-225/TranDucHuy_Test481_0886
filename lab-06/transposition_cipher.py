import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.transposition import Ui_MainWindow
import requests

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Kết nối các nút bấm đúng theo tên bạn đã đặt
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        # Đường dẫn API Flask của bạn
        url = "http://127.0.0.1:5000/api/transposition/encrypt"
        
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.toPlainText()
        }
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                # Hiển thị kết quả vào ô Cipher Text
                self.ui.txt_cipher_text.setPlainText(data.get("encrypted_message", ""))
            else:
                self.show_message("Lỗi", "Không thể mã hóa. Vui lòng kiểm tra lại API.")
        except requests.exceptions.RequestException as e:
            self.show_message("Lỗi kết nối", f"Không thể kết nối đến Server: {e}")

    def call_api_decrypt(self):
        # Đường dẫn API Flask của bạn
        url = "http://127.0.0.1:5000/api/transposition/decrypt"
        
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.toPlainText()
        }
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                # Hiển thị kết quả ngược lại ô Plain Text
                self.ui.txt_plain_text.setPlainText(data.get("decrypted_message", ""))
            else:
                self.show_message("Lỗi", "Không thể giải mã. Vui lòng kiểm tra lại dữ liệu.")
        except requests.exceptions.RequestException as e:
            self.show_message("Lỗi kết nối", f"Không thể kết nối đến Server: {e}")

    def show_message(self, title, content):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle(title)
        msg.setText(content)
        msg.exec_()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())