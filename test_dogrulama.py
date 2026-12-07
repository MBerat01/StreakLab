
import unittest

from storage import verileri_dogrula
from datetime import date, timedelta
from copy import deepcopy


class TestDogrulama(unittest.TestCase):

    # Her testten önce geçerli örnek veri oluştur
    def setUp(self):

        self.bugun = date.today()

        self.ornek = {
            "id": 1,
            "ad": "Kitap okuma",
            "aciklama": "Her gün 20 sayfa",
            "baslangic_tarihi": str(self.bugun),
            "tamamlanan_gunler": []
        }


    # TEST 1: Geçerli veri
    def test_gecerli_veri(self):

        self.assertTrue(
            verileri_dogrula([self.ornek])
        )


    # TEST 2: Tekrarlanan ID
    def test_tekrarlanan_id(self):

        veriler = [
            self.ornek,
            deepcopy(self.ornek)
        ]

        with self.assertRaises(ValueError):

            verileri_dogrula(veriler)


    # TEST 3: Boş alışkanlık adı
    def test_bos_aliskanlik_adi(self):

        veri = deepcopy(self.ornek)

        veri["ad"] = ""

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


    # TEST 4: Eksik veri alanı
    def test_eksik_veri_alani(self):

        veri = deepcopy(self.ornek)

        del veri["aciklama"]

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


    # TEST 5: Geçersiz tarih
    def test_gecersiz_tarih(self):

        veri = deepcopy(self.ornek)

        veri["baslangic_tarihi"] = "2026-13-45"

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


    # TEST 6: Gelecekteki tamamlanma tarihi
    def test_gelecekteki_tarih(self):

        veri = deepcopy(self.ornek)

        veri["tamamlanan_gunler"] = [
            str(self.bugun + timedelta(days=1))
        ]

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


    # TEST 7: Tekrarlanan tamamlanma tarihi
    def test_tekrarlanan_tarih(self):

        veri = deepcopy(self.ornek)

        veri["tamamlanan_gunler"] = [
            str(self.bugun),
            str(self.bugun)
        ]

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


    # TEST 8: Başlangıçtan önceki tarih
    def test_baslangictan_onceki_tarih(self):

        veri = deepcopy(self.ornek)

        veri["tamamlanan_gunler"] = [
            str(self.bugun - timedelta(days=1))
        ]

        with self.assertRaises(ValueError):

            verileri_dogrula([veri])


# Dosya doğrudan çalıştırıldığında
if __name__ == "__main__":

    unittest.main(verbosity=2)

