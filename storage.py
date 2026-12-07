import json
import os
from datetime import date

DOSYA_ADI = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data.json"
)

ID_DOSYASI = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "id_counter.json"
)

# JSON verilerinin doğrulanması
def verileri_dogrula(aliskanliklar):

    if not isinstance(aliskanliklar, list):
        raise ValueError("Veriler liste biçiminde olmalıdır.")

    kullanilan_idler = []

    gerekli_alanlar = [
        "id",
        "ad",
        "aciklama",
        "baslangic_tarihi",
        "tamamlanan_gunler"
    ]

    for aliskanlik in aliskanliklar:

        if not isinstance(aliskanlik, dict):
            raise ValueError("Alışkanlık sözlük biçiminde olmalıdır.")

        for alan in gerekli_alanlar:
            if alan not in aliskanlik:
                raise ValueError("Eksik veri alanı: " + alan)

        # ID kontrolü
        if type(aliskanlik["id"]) != int or aliskanlik["id"] <= 0:
            raise ValueError("Geçersiz ID değeri.")

        if aliskanlik["id"] in kullanilan_idler:
            raise ValueError("Tekrarlanan ID bulundu.")

        kullanilan_idler.append(aliskanlik["id"])

        # Alışkanlık adı kontrolü
        if not isinstance(aliskanlik["ad"], str):
            raise ValueError("Alışkanlık adı metin olmalıdır.")

        if aliskanlik["ad"].strip() == "":
            raise ValueError("Alışkanlık adı boş olamaz.")

        if not isinstance(aliskanlik["aciklama"], str):
            raise ValueError("Açıklama metin olmalıdır.")

        # Başlangıç tarihi kontrolü
        try:
            baslangic = date.fromisoformat(
                aliskanlik["baslangic_tarihi"]
            )

            if str(baslangic) != aliskanlik["baslangic_tarihi"]:
                raise ValueError

        except (ValueError, TypeError):
            raise ValueError("Geçersiz başlangıç tarihi.")

        if baslangic > date.today():
            raise ValueError("Başlangıç tarihi gelecekte olamaz.")

        # Tamamlanan günlerin kontrolü
        gunler = aliskanlik["tamamlanan_gunler"]

        if not isinstance(gunler, list):
            raise ValueError("Tamamlanan günler liste olmalıdır.")

        kontrol_edilen_gunler = []

        for gun in gunler:

            try:
                tarih = date.fromisoformat(gun)

                if str(tarih) != gun:
                    raise ValueError

            except (ValueError, TypeError):
                raise ValueError("Geçersiz tamamlanma tarihi.")

            if tarih < baslangic:
                raise ValueError("Tamamlanma tarihi başlangıçtan önce olamaz.")

            if tarih > date.today():
                raise ValueError("Tamamlanma tarihi gelecekte olamaz.")

            if gun in kontrol_edilen_gunler:
                raise ValueError("Tekrarlanan tamamlanma tarihi.")

            kontrol_edilen_gunler.append(gun)

    return True


# JSON dosyasına güvenli veri kaydetme
def verileri_kaydet(aliskanliklar):
    verileri_dogrula(aliskanliklar)
    gecici_dosya = DOSYA_ADI + ".tmp"

    try:
        with open(gecici_dosya, "w", encoding="utf-8") as dosya:

            json.dump(
                aliskanliklar,
                dosya,
                ensure_ascii=False,
                indent=4
            )

        os.replace(gecici_dosya, DOSYA_ADI)

    except OSError:
        raise OSError("Veriler dosyaya kaydedilemedi.")


# JSON dosyasından güvenli veri yükleme
def verileri_yukle():

    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:

            veriler = json.load(dosya)

        verileri_dogrula(veriler)

        return veriler

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("JSON dosyası bozuk veya boş.")

    except OSError:
        raise OSError("Veri dosyası okunamadı.")

# Son kullanılan ID değerini okuma
def son_id_yukle():

    try:
        with open(ID_DOSYASI, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)

        if type(veri) != int or veri < 0:
            raise ValueError("Geçersiz ID sayacı.")

        return veri

    except FileNotFoundError:
        return 0

    except json.JSONDecodeError:
        raise ValueError("ID sayacı dosyası bozuk.")


# Son kullanılan ID değerini kaydetme
def son_id_kaydet(son_id):

    gecici_dosya = ID_DOSYASI + ".tmp"

    with open(gecici_dosya, "w", encoding="utf-8") as dosya:
        json.dump(son_id, dosya)

    os.replace(gecici_dosya, ID_DOSYASI)