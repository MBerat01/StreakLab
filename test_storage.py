
import unittest
import storage
import tempfile
import os

from datetime import date


class TestStorage(unittest.TestCase):

    # Her testten önce çalışır
    def setUp(self):

        # Orijinal dosya yolunu sakla
        self.orijinal_dosya = storage.DOSYA_ADI

        # Geçici test klasörü oluştur
        self.klasor = tempfile.TemporaryDirectory()

        # Test dosyasının yolunu belirle
        storage.DOSYA_ADI = os.path.join(
            self.klasor.name,
            "test_data.json"
        )


    # Her testten sonra çalışır
    def tearDown(self):

        # Orijinal dosya yolunu geri yükle
        storage.DOSYA_ADI = self.orijinal_dosya

        # Geçici test klasörünü temizle
        self.klasor.cleanup()


    # TEST 1: Dosya bulunamadığında
    def test_dosya_bulunamadiginda(self):

        sonuc = storage.verileri_yukle()

        self.assertEqual(sonuc, [])


    # TEST 2: Veri kaydetme ve yükleme
    def test_veri_kaydetme_ve_yukleme(self):

        test_verisi = [
            {
                "id": 1,
                "ad": "Test alışkanlığı",
                "aciklama": "Her gün 10 dakika",
                "baslangic_tarihi": str(date.today()),
                "tamamlanan_gunler": []
            }
        ]

        storage.verileri_kaydet(test_verisi)

        sonuc = storage.verileri_yukle()

        self.assertEqual(sonuc, test_verisi)


    # TEST 3: Bozuk JSON dosyası
    def test_bozuk_json_dosyasi(self):

        with open(
            storage.DOSYA_ADI,
            "w",
            encoding="utf-8"
        ) as dosya:

            dosya.write("Bozuk JSON içeriği")

        with self.assertRaises(ValueError):

            storage.verileri_yukle()


# Dosya doğrudan çalıştırıldığında
if __name__ == "__main__":

    unittest.main(verbosity=2)
