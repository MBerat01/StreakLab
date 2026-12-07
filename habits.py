from datetime import date
from storage import (
    verileri_kaydet,
    son_id_yukle,
    son_id_kaydet
)


# Kalıcı benzersiz ID oluşturma fonksiyonu
def id_olustur(aliskanliklar):

    en_buyuk_id = son_id_yukle()

    for aliskanlik in aliskanliklar:

        if aliskanlik["id"] > en_buyuk_id:
            en_buyuk_id = aliskanlik["id"]

    yeni_id = en_buyuk_id + 1

    son_id_kaydet(yeni_id)

    return yeni_id


# Alışkanlık ekleme fonksiyonu
def aliskanlik_ekle(aliskanliklar, ad, aciklama):

    ad = ad.strip()
    aciklama = aciklama.strip()

    # Boş alışkanlık adı kontrolü
    if ad == "":
        return False, "Alışkanlık adı boş bırakılamaz."

    # Boş açıklama kontrolü
    if aciklama == "":
        return False, "Alışkanlık açıklaması boş bırakılamaz."

    # Tekrarlanan alışkanlık kontrolü
    for aliskanlik in aliskanliklar:

        if aliskanlik["ad"].casefold() == ad.casefold():
            return False, "Bu alışkanlık zaten mevcut."

    yeni_aliskanlik = {
        "id": id_olustur(aliskanliklar),
        "ad": ad,
        "aciklama": aciklama,
        "baslangic_tarihi": str(date.today()),
        "tamamlanan_gunler": []
    }

    aliskanliklar.append(yeni_aliskanlik)

    verileri_kaydet(aliskanliklar)

    return True, "Alışkanlık başarıyla eklendi!"


# Alışkanlık bulma fonksiyonu
def aliskanlik_bul(aliskanliklar, aliskanlik_id):

    for aliskanlik in aliskanliklar:
        if aliskanlik["id"] == aliskanlik_id:
            return aliskanlik

    return None


# Alışkanlık silme fonksiyonu
def aliskanlik_sil(aliskanliklar, aliskanlik_id):

    aliskanlik = aliskanlik_bul(
        aliskanliklar, aliskanlik_id
    )

    if aliskanlik is None:
        return False, "Alışkanlık bulunamadı."

    aliskanliklar.remove(aliskanlik)

    verileri_kaydet(aliskanliklar)

    return True, "Alışkanlık başarıyla silindi!"


# Alışkanlık güncelleme fonksiyonu
def aliskanlik_guncelle(aliskanliklar, aliskanlik_id,
                       yeni_ad, yeni_aciklama):

    aliskanlik = aliskanlik_bul(
        aliskanliklar, aliskanlik_id
    )

    if aliskanlik is None:
        return False, "Alışkanlık bulunamadı."

    yeni_ad = yeni_ad.strip()
    yeni_aciklama = yeni_aciklama.strip()

    if yeni_ad != "":
        aliskanlik["ad"] = yeni_ad

    if yeni_aciklama != "":
        aliskanlik["aciklama"] = yeni_aciklama

    verileri_kaydet(aliskanliklar)

    return True, "Alışkanlık başarıyla güncellendi!"


# Günlük alışkanlık tamamlama fonksiyonu
def aliskanlik_tamamla(aliskanliklar, aliskanlik_id):

    aliskanlik = aliskanlik_bul(
        aliskanliklar, aliskanlik_id
    )

    if aliskanlik is None:
        return False, "Alışkanlık bulunamadı."

    bugun = str(date.today())

    if bugun in aliskanlik["tamamlanan_gunler"]:
        return False, "Bu alışkanlık bugün zaten tamamlandı."

    aliskanlik["tamamlanan_gunler"].append(bugun)

    verileri_kaydet(aliskanliklar)

    return True, "Alışkanlık başarıyla tamamlandı!"
