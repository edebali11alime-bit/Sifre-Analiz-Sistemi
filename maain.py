import sys
from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QCheckBox, QPushButton, QMessageBox
from PySide6.QtCore import QTimer
# İşte tam burada yukarıda yazdığımız bağımsız analiz dosyasını içeri çağırıyoruz!
from analiz import SifreAnalizMotoru 

class ParolaUretimVeAnalizEkrani(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Güçlü Şifre Kontrol Sistemi")
        self.setFixedSize(400, 320)
        
        # Analiz dosyamızdaki motoru buraya bağlıyoruz
        self.analiz_motoru = SifreAnalizMotoru()
        
        # Arayüz Elemanları (Senin Tasarımların)
        self.txt_uretilen_parola = QLineEdit(self)
        self.txt_uretilen_parola.setReadOnly(True)
        self.txt_uretilen_parola.setPlaceholderText("Kutucukları işaretleyin...")
        self.txt_uretilen_parola.setGeometry(30, 30, 340, 35)
        self.txt_uretilen_parola.setStyleSheet("font-size: 14px; padding-left: 5px;")
        
        self.chk_buyuk = QCheckBox("Büyük Harf", self)
        self.chk_buyuk.setGeometry(30, 85, 200, 20)
        
        self.chk_kucuk = QCheckBox("Küçük Harf", self)
        self.chk_kucuk.setGeometry(30, 115, 200, 20)
        
        self.chk_rakam = QCheckBox("Rakam", self)
        self.chk_rakam.setGeometry(30, 145, 200, 20)
        
        self.chk_simge = QCheckBox("Sembol", self)
        self.chk_simge.setGeometry(30, 175, 200, 20)
        
        for cb in [self.chk_buyuk, self.chk_kucuk, self.chk_rakam, self.chk_simge]:
            cb.setStyleSheet("font-size: 13px;")
            cb.stateChanged.connect(self.arayuz_dinamik_tetikleme)
        
        self.btn_kopyala = QPushButton("KOPYALA", self)
        self.btn_kopyala.setGeometry(30, 230, 340, 40)
        self.btn_kopyala.setStyleSheet("font-weight: bold; font-size: 13px; background-color: #f0f0f0;")
        self.btn_kopyala.clicked.connect(self.kopyala_aksiyonu)

    def arayuz_dinamik_tetikleme(self):
        # Kutuların durumunu alıp analiz dosyasındaki motora gönderiyoruz
        b = self.chk_buyuk.isChecked()
        k = self.chk_kucuk.isChecked()
        r = self.chk_rakam.isChecked()
        s = self.chk_simge.isChecked()
        
        # Şifreyi bizim yerimize analiz motoru üretiyor
        yeni_sifre = self.analiz_motoru.sifre_olustur(b, k, r, s)
        self.txt_uretilen_parola.setText(yeni_sifre)

    def kopyala_aksiyonu(self):
        parola_metni = self.txt_uretilen_parola.text()
        if parola_metni == "":
            QMessageBox.warning(self, "Hata", "Kopyalanacak şifre belirlenmedi!")
            return

        # Panoya kopyala
        pano = QApplication.clipboard()
        if pano:
            pano.setText(parola_metni)

        # Şifreyi kaydedip loglaması için analiz.py'deki motora gönderiyoruz
        kayit_tarihi = self.analiz_motoru.veritabanina_logla(parola_metni)

        # Terminale işlem özetini basıyoruz (Çalıştığını görmen için)
        if kayit_tarihi:
            print("\n=== ANALİZ KATMANI LOGLANDI ===")
            print(f"Şifre: {parola_metni}")
            print(f"Zaman: {kayit_tarihi} -> Başarıyla MySQL'e aktarıldı.")
            print("===============================")

        # Görsel Efekt: Buton 2 saniyeliğine KOPYALANDI olur
        self.btn_kopyala.setText("KOPYALANDI!")
        self.btn_kopyala.setStyleSheet("font-weight: bold; font-size: 13px; background-color: #28a745; color: white;")
        QTimer.singleShot(2000, self.butonu_eski_haline_getir)

        # Bilgi Mesajı Box'ı
        QMessageBox.information(self, "Bilgi", f"Parola kopyalandı ve analiz katmanı tarafından MySQL'e loglandı.\nZaman: {kayit_tarihi}")

    def butonu_eski_haline_getir(self):
        self.btn_kopyala.setText("KOPYALA")
        self.btn_kopyala.setStyleSheet("font-weight: bold; font-size: 13px; background-color: #f0f0f0; color: black;")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    pencere = ParolaUretimVeAnalizEkrani()
    pencere.show()
    sys.exit(app.exec())