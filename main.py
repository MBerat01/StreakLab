
# Gerekli modüllerin içe aktarılması

from storage import verileri_yukle

from habits import (
    aliskanlik_ekle,
    aliskanlik_sil,
    aliskanlik_guncelle,
    aliskanlik_tamamla
)

from streak import (
    guncel_streak_hesapla,
    en_uzun_streak_hesapla,
    istatistik_hesapla,
    haftalik_basari_hesapla
)


# Alışkanlık listeleme fonksiyonu
def aliskanlik_listele(aliskanliklar):

    if len(aliskanliklar) == 0:
        print("Henüz alışkanlık bulunmamaktadır.")
        return

    print("\n--- ALIŞKANLIKLARIM ---")

    for aliskanlik in aliskanliklar:

        gunler = aliskanlik["tamamlanan_gunler"]

        guncel = guncel_streak_hesapla(gunler)
        en_uzun = en_uzun_streak_hesapla(gunler)

        istatistik = istatistik_hesapla(aliskanlik)
        haftalik = haftalik_basari_hesapla(aliskanlik)

        print("ID:", aliskanlik["id"])
        print("Ad:", aliskanlik["ad"])
        print("Açıklama:", aliskanlik["aciklama"])
        print("Başlangıç tarihi:", aliskanlik["baslangic_tarihi"])
        print("Tamamlanan günler:", gunler)

        print("Güncel streak:", guncel, "gün")
        print("En uzun streak:", en_uzun, "gün")

        print("Toplam gün:", istatistik["toplam_gun"])
        print("Tamamlanan gün:", istatistik["tamamlanan_gun"])
        print("Kaçırılan gün:", istatistik["kacirilan_gun"])

        print("Genel başarı oranı: %", istatistik["basari_orani"])
        print("Haftalık başarı oranı: %", haftalik)

        print("------------------------")


# Kullanıcıdan ID alma fonksiyonu
def id_al(mesaj):

    try:
        return int(input(mesaj))

    except ValueError:
        print("Lütfen geçerli bir sayı giriniz.")
        return None


# Ana menü fonksiyonu
def menu():

    aliskanliklar = verileri_yukle()

    while True:

        print("\n================================")
        print("           STREAKLAB")
        print("   Alışkanlık Takip Uygulaması")
        print("================================")

        print("1 - Alışkanlık ekle")
        print("2 - Alışkanlıkları listele")
        print("3 - Alışkanlık sil")
        print("4 - Alışkanlık güncelle")
        print("5 - Alışkanlık tamamla")
        print("0 - Çıkış")

        print("================================")

        secim = input(
            "Yapmak istediğiniz işlemi seçiniz: "
        ).strip()

        # Alışkanlık ekleme
        if secim == "1":

            ad = input("Alışkanlık adı: ")
            aciklama = input("Alışkanlık açıklaması: ")

            basarili, mesaj = aliskanlik_ekle(
                aliskanliklar, ad, aciklama
            )

            print(mesaj)

        # Alışkanlık listeleme
        elif secim == "2":

            aliskanlik_listele(aliskanliklar)

        # Alışkanlık silme
        elif secim == "3":

            aliskanlik_listele(aliskanliklar)

            if len(aliskanliklar) == 0:
                continue

            secilen_id = id_al(
                "Silinecek alışkanlığın ID'si: "
            )

            if secilen_id is not None:

                basarili, mesaj = aliskanlik_sil(
                    aliskanliklar, secilen_id
                )

                print(mesaj)

        # Alışkanlık güncelleme
        elif secim == "4":

            aliskanlik_listele(aliskanliklar)

            if len(aliskanliklar) == 0:
                continue

            secilen_id = id_al(
                "Güncellenecek alışkanlığın ID'si: "
            )

            if secilen_id is not None:

                yeni_ad = input("Yeni alışkanlık adı: ")
                yeni_aciklama = input("Yeni açıklama: ")

                basarili, mesaj = aliskanlik_guncelle(
                    aliskanliklar,
                    secilen_id,
                    yeni_ad,
                    yeni_aciklama
                )

                print(mesaj)

        # Alışkanlık tamamlama
        elif secim == "5":

            aliskanlik_listele(aliskanliklar)

            if len(aliskanliklar) == 0:
                continue

            secilen_id = id_al(
                "Tamamlanan alışkanlığın ID'si: "
            )

            if secilen_id is not None:

                basarili, mesaj = aliskanlik_tamamla(
                    aliskanliklar, secilen_id
                )

                print(mesaj)

        # Programdan çıkış
        elif secim == "0":

            print("StreakLab uygulamasından çıkılıyor.")
            break

        else:

            print("Geçersiz seçim. Lütfen tekrar deneyiniz.")


# Programın güvenli şekilde başlatılması
if __name__ == "__main__":

    try:
        menu()

    except ValueError as hata:
        print("\nVeri hatası:", hata)
        print("Lütfen veri dosyasını kontrol ediniz.")

    except OSError as hata:
        print("\nDosya hatası:", hata)
        print("Dosya erişim izinlerini kontrol ediniz.")

    except KeyboardInterrupt:
        print("\nStreakLab uygulamasından çıkılıyor.")
