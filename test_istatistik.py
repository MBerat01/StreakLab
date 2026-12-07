
import unittest

from datetime import date

from streak import (
    istatistik_hesapla,
    haftalik_basari_hesapla
)


class TestIstatistik(unittest.TestCase):

    # Her test için sabit referans tarihi
    def setUp(self):

        self.bugun = date(2026, 12, 3)


    # TEST 1: Yeni oluşturulan alışkanlık
    def test_yeni_aliskanlik(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-12-03",
            "tamamlanan_gunler": []
        }

        sonuc = istatistik_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc["toplam_gun"], 1)

        self.assertEqual(sonuc["tamamlanan_gun"], 0)

        self.assertEqual(sonuc["kacirilan_gun"], 0)

        self.assertEqual(sonuc["basari_orani"], 0)


    # TEST 2: Bugün tamamlanan alışkanlık
    def test_bugun_tamamlanan_aliskanlik(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-12-03",
            "tamamlanan_gunler": [
                "2026-12-03"
            ]
        }

        sonuc = istatistik_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc["tamamlanan_gun"], 1)

        self.assertEqual(sonuc["kacirilan_gun"], 0)

        self.assertEqual(sonuc["basari_orani"], 100)


    # TEST 3: Hiç tamamlanmamış alışkanlık
    def test_hic_tamamlanmamis_aliskanlik(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-11-29",
            "tamamlanan_gunler": []
        }

        sonuc = istatistik_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc["toplam_gun"], 5)

        self.assertEqual(sonuc["tamamlanan_gun"], 0)

        self.assertEqual(sonuc["kacirilan_gun"], 4)

        self.assertEqual(sonuc["basari_orani"], 0)


    # TEST 4: Kısmi başarı
    def test_kismi_basari(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-11-29",
            "tamamlanan_gunler": [
                "2026-11-29",
                "2026-12-03"
            ]
        }

        sonuc = istatistik_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc["toplam_gun"], 5)

        self.assertEqual(sonuc["tamamlanan_gun"], 2)

        self.assertEqual(sonuc["kacirilan_gun"], 3)

        self.assertEqual(sonuc["basari_orani"], 40)


    # TEST 5: Tam başarı
    def test_tam_basari(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-11-29",
            "tamamlanan_gunler": [
                "2026-11-29",
                "2026-11-30",
                "2026-12-01",
                "2026-12-02",
                "2026-12-03"
            ]
        }

        sonuc = istatistik_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc["basari_orani"], 100)

        self.assertEqual(sonuc["kacirilan_gun"], 0)


    # TEST 6: Yedi günden yeni alışkanlık
    def test_yedi_gunden_yeni_aliskanlik(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-12-01",
            "tamamlanan_gunler": [
                "2026-12-01",
                "2026-12-03"
            ]
        }

        sonuc = haftalik_basari_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc, 66.67)


    # TEST 7: Son yedi günlük başarı
    def test_son_yedi_gunluk_basari(self):

        aliskanlik = {
            "baslangic_tarihi": "2026-11-20",
            "tamamlanan_gunler": [
                "2026-11-20",
                "2026-11-21",
                "2026-11-27",
                "2026-11-28",
                "2026-12-01",
                "2026-12-02",
                "2026-12-03"
            ]
        }

        sonuc = haftalik_basari_hesapla(
            aliskanlik, self.bugun
        )

        self.assertEqual(sonuc, 71.43)


# Dosya doğrudan çalıştırıldığında
if __name__ == "__main__":

    unittest.main(verbosity=2)

