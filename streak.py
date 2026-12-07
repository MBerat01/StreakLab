
from datetime import date, timedelta


# Güncel streak hesaplama fonksiyonu
def guncel_streak_hesapla(tamamlanan_gunler, bugun=None):

    if bugun is None:
        bugun = date.today()

    streak = 0
    kontrol_tarihi = bugun

    if str(kontrol_tarihi) not in tamamlanan_gunler:
        kontrol_tarihi = kontrol_tarihi - timedelta(days=1)

    while str(kontrol_tarihi) in tamamlanan_gunler:
        streak += 1
        kontrol_tarihi = kontrol_tarihi - timedelta(days=1)

    return streak


# En uzun streak hesaplama fonksiyonu
def en_uzun_streak_hesapla(tamamlanan_gunler):

    if len(tamamlanan_gunler) == 0:
        return 0

    tarihler = []

    for gun in tamamlanan_gunler:
        tarihler.append(date.fromisoformat(gun))

    tarihler.sort()

    mevcut_streak = 1
    en_uzun_streak = 1

    for i in range(1, len(tarihler)):

        fark = tarihler[i] - tarihler[i - 1]

        if fark.days == 1:
            mevcut_streak += 1

        elif fark.days > 1:
            mevcut_streak = 1

        if mevcut_streak > en_uzun_streak:
            en_uzun_streak = mevcut_streak

    return en_uzun_streak


# İstatistiksel hesaplama fonksiyonu
def istatistik_hesapla(aliskanlik, bugun=None):

    if bugun is None: 
        bugun = date.today()

    baslangic = date.fromisoformat(
        aliskanlik["baslangic_tarihi"]
    )

    tamamlanan_gunler = aliskanlik["tamamlanan_gunler"]

    toplam_gun = (bugun - baslangic).days + 1

    tamamlanan_gun = len(tamamlanan_gunler)

    kacirilan_gun = toplam_gun - tamamlanan_gun

    if str(bugun) not in tamamlanan_gunler:
        kacirilan_gun -= 1

    if toplam_gun > 0:
        basari_orani = (tamamlanan_gun / toplam_gun) * 100

    else:
        basari_orani = 0

    istatistikler = {
        "toplam_gun": toplam_gun,
        "tamamlanan_gun": tamamlanan_gun,
        "kacirilan_gun": kacirilan_gun,
        "basari_orani": round(basari_orani, 2)
    }

    return istatistikler


# Haftalık başarı oranı hesaplama fonksiyonu
def haftalik_basari_hesapla(aliskanlik, bugun=None):

    if bugun is None:
        bugun = date.today()

    baslangic = date.fromisoformat(
        aliskanlik["baslangic_tarihi"]
    )

    tamamlanan_gunler = aliskanlik["tamamlanan_gunler"]

    haftalik_tamamlanan = 0
    aktif_gun = 0

    for i in range(7):

        kontrol_tarihi = bugun - timedelta(days=i)

        if kontrol_tarihi >= baslangic:

            aktif_gun += 1

            if str(kontrol_tarihi) in tamamlanan_gunler:
                haftalik_tamamlanan += 1

    if aktif_gun > 0:
        basari = (haftalik_tamamlanan / aktif_gun) * 100

    else:
        basari = 0

    return round(basari, 2)
