
import unittest

from datetime import date

from streak import (
    guncel_streak_hesapla,
    en_uzun_streak_hesapla
)


class TestStreak(unittest.TestCase):

    # TEST 1: Boş liste
    def test_bos_liste(self):

        self.assertEqual(
            guncel_streak_hesapla([]), 0
        )

        self.assertEqual(
            en_uzun_streak_hesapla([]), 0
        )


    # TEST 2: Ardışık günler
    def test_ardisik_gunler(self):

        gunler = [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 3)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 3: Bugün henüz tamamlanmadı
    def test_bugun_henuz_tamamlanmadi(self):

        gunler = [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 4)
            ), 3
        )


    # TEST 4: Seri bozuldu
    def test_seri_bozuldu(self):

        gunler = [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 5)
            ), 0
        )


    # TEST 5: Ay geçişi
    def test_ay_gecisi(self):

        gunler = [
            "2026-11-29",
            "2026-11-30",
            "2026-12-01"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 1)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 6: Yıl geçişi
    def test_yil_gecisi(self):

        gunler = [
            "2026-12-30",
            "2026-12-31",
            "2027-01-01"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2027, 1, 1)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 7: Artık yıl
    def test_artik_yil(self):

        gunler = [
            "2028-02-28",
            "2028-02-29",
            "2028-03-01"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2028, 3, 1)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 8: Karışık sıralanmış tarihler
    def test_karisik_tarihler(self):

        gunler = [
            "2026-12-03",
            "2026-12-01",
            "2026-12-02"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 3)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 9: Tekrarlanan tarihler
    def test_tekrarlanan_tarihler(self):

        gunler = [
            "2026-12-01",
            "2026-12-02",
            "2026-12-02",
            "2026-12-03"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 3)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 3
        )


    # TEST 10: Birden fazla seri
    def test_birden_fazla_seri(self):

        gunler = [
            "2026-11-20",
            "2026-11-21",
            "2026-11-22",
            "2026-11-23",
            "2026-11-24",
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]

        self.assertEqual(
            guncel_streak_hesapla(
                gunler, date(2026, 12, 3)
            ), 3
        )

        self.assertEqual(
            en_uzun_streak_hesapla(gunler), 5
        )


# Dosya doğrudan çalıştırıldığında
if __name__ == "__main__":

    unittest.main(verbosity=2)
