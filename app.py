import streamlit as st
import pandas as pd
import altair as alt

from datetime import date, timedelta
from html import escape

from storage import verileri_yukle

from habits import (
    aliskanlik_ekle,
    aliskanlik_tamamla,
    aliskanlik_sil,
    aliskanlik_guncelle
)

from streak import (
    guncel_streak_hesapla,
    en_uzun_streak_hesapla,
    istatistik_hesapla,
    haftalik_basari_hesapla
)


# ==========================================
# 1. SAYFA AYARLARI
# ==========================================

st.set_page_config(
    page_title="StreakLab",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. PROFESYONEL CSS TASARIMI
# ==========================================

st.markdown("""
<style>

/* Genel arka plan */
.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

/* Ana içerik */
.block-container {
    max-width: 1400px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

/* Sol navigasyon */
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263244;
}

[data-testid="stHeader"] {
    background-color: #0b1120;
}

/* Başlıklar */
h1, h2, h3 {
    color: #f8fafc !important;
    letter-spacing: -0.5px;
}

/* Açıklamalar */
[data-testid="stCaptionContainer"] p {
    color: #94a3b8;
}

/* Marka kimliği */
.brand {
    font-size: 30px;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: -1px;
    margin-bottom: 4px;
}

.brand-accent {
    color: #f97316;
}

.brand-subtitle {
    font-size: 12px;
    color: #94a3b8;
    letter-spacing: 0.5px;
}

/* Karşılama alanı */
.hero {
    background: linear-gradient(
        110deg,
        #1e293b,
        #172033,
        #2c211d
    );
    border: 1px solid #334155;
    border-radius: 22px;
    padding: 30px;
    margin-bottom: 24px;
}

.hero-label {
    color: #fb923c;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-title {
    color: #f8fafc;
    font-size: clamp(24px, 4vw, 36px);
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 8px;
}

.hero-description {
    color: #cbd5e1;
    font-size: 15px;
}

/* Özel istatistik kartları */
.metric-card {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 22px;
    min-height: 155px;
    margin-bottom: 10px;
}

.metric-icon {
    font-size: 24px;
    margin-bottom: 8px;
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
    font-weight: 500;
}

.metric-value {
    font-size: clamp(18px, 1.8vw, 30px);
    font-weight: 800;
    margin-top: 8px;
    white-space: nowrap;
    overflow-wrap: normal;
    letter-spacing: -0.8px;
    font-variant-numeric: tabular-nums;
}

/* Standart gösterge kartları */
[data-testid="stMetric"] {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 16px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

[data-testid="stMetricValue"] {
    color: #f8fafc;
}

/* Alışkanlık kartları */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #111827;
    border-radius: 16px;
}

[data-testid="stExpander"] {
    background-color: #172033;
    border-radius: 12px;
}

/* Butonlar */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    border-color: #f97316;
    color: #fb923c;
}

/* İlerleme çubuğu */
.stProgress > div > div > div > div {
    background: linear-gradient(
        90deg,
        #16a34a,
        #4ade80
    );
    border-radius: 10px;
}

/* Navigasyon seçenekleri */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 6px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 9px 6px;
    border-radius: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #1e293b;
}

/* Günlük durum kutuları */
.day-box {
    border-radius: 8px;
    padding: 10px 2px;
    margin-bottom: 5px;
    text-align: center;
    color: white;
    font-size: 18px;
    font-weight: bold;
}

/* Alt bilgi */
.footer {
    color: #64748b;
    text-align: center;
    font-size: 12px;
    padding: 15px;
}

/* Küçük ekranlar */
@media (max-width: 768px) {

    .block-container {
        padding-top: 1.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 20px;
    }

    .metric-card {
        padding: 16px;
        min-height: 125px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. VERİLERİN YÜKLENMESİ
# ==========================================

try:
    aliskanliklar = verileri_yukle()

except (ValueError, OSError) as hata:
    st.error(str(hata))
    st.stop()


bugun = date.today()

gun_adlari = [
    "Pzt", "Sal", "Çar", "Per",
    "Cum", "Cmt", "Paz"
]

ay_adlari = [
    "Ocak", "Şubat", "Mart", "Nisan",
    "Mayıs", "Haziran", "Temmuz",
    "Ağustos", "Eylül", "Ekim",
    "Kasım", "Aralık"
]

tarih_metni = (
    f"{bugun.day} "
    f"{ay_adlari[bugun.month - 1]} "
    f"{bugun.year}"
)


# ==========================================
# 4. YARDIMCI FONKSİYONLAR
# ==========================================

# Başarılı işlem mesajı
def basarili_islem(mesaj):

    st.session_state["islem_mesaji"] = mesaj
    st.rerun()


# Alışkanlık işlemlerinin yönetilmesi
def islem_yap(fonksiyon, *parametreler):

    try:

        basarili, mesaj = fonksiyon(*parametreler)

        if basarili:
            basarili_islem(mesaj)

        else:
            st.error(mesaj)

    except (ValueError, OSError) as hata:

        st.error(str(hata))
        st.stop()


# Profesyonel gösterge kartı
def metrik_karti(baslik, deger, ikon, renk):

    st.html(f"""
<div class="metric-card">
    <div class="metric-icon">
        {escape(str(ikon))}
    </div>
    <div class="metric-label">
        {escape(str(baslik))}
    </div>
    <div class="metric-value" style="color:{renk};">
        {escape(str(deger))}
    </div>
</div>
""")

# Sayfa karşılama alanı
def sayfa_basligi(etiket, baslik, aciklama):

    st.html(f"""
<div class="hero">
    <div class="hero-label">
        {escape(str(etiket))}
    </div>
    <div class="hero-title">
        {escape(str(baslik))}
    </div>
    <div class="hero-description">
        {escape(str(aciklama))}
    </div>
</div>
""")


# Genel performans hesaplamaları
def genel_performans_hesapla():

    toplam = len(aliskanliklar)
    tamamlanan = 0
    en_iyi_seri = 0
    toplam_basari = 0

    for aliskanlik in aliskanliklar:

        gunler = aliskanlik["tamamlanan_gunler"]

        if str(bugun) in gunler:
            tamamlanan += 1

        en_uzun = en_uzun_streak_hesapla(gunler)

        if en_uzun > en_iyi_seri:
            en_iyi_seri = en_uzun

        istatistik = istatistik_hesapla(
            aliskanlik,
            bugun
        )

        toplam_basari += istatistik["basari_orani"]

    if toplam > 0:

        ilerleme = tamamlanan / toplam
        ortalama_basari = toplam_basari / toplam

    else:

        ilerleme = 0
        ortalama_basari = 0

    return {
        "toplam": toplam,
        "tamamlanan": tamamlanan,
        "en_iyi_seri": en_iyi_seri,
        "ilerleme": ilerleme,
        "ortalama_basari": round(
            ortalama_basari, 2
        )
    }


# Günlük performans verilerinin hazırlanması
def gunluk_verileri_olustur(
    gun_sayisi,
    secili_aliskanliklar
):

    veriler = []

    for i in range(gun_sayisi - 1, -1, -1):

        kontrol_tarihi = bugun - timedelta(days=i)

        aktif = 0
        tamamlanan = 0

        for aliskanlik in secili_aliskanliklar:

            baslangic = date.fromisoformat(
                aliskanlik["baslangic_tarihi"]
            )

            if kontrol_tarihi >= baslangic:

                aktif += 1

                if str(kontrol_tarihi) in (
                    aliskanlik["tamamlanan_gunler"]
                ):

                    tamamlanan += 1

        tamamlanmayan = aktif - tamamlanan

        if aktif > 0:

            basari = (
                tamamlanan / aktif
            ) * 100

        else:

            basari = None

        veriler.append({

            "Tarih": kontrol_tarihi,

            "Aktif alışkanlık": aktif,

            "Tamamlanan": tamamlanan,

            "Tamamlanmayan": tamamlanmayan,

            "Başarı oranı": (
                round(basari, 2)
                if basari is not None
                else None
            )

        })

    return pd.DataFrame(veriler)


# Alışkanlık seçim menüsü
def aliskanlik_secimi(anahtar):

    secenekler = [0]

    etiketler = {
        0: "Tüm alışkanlıklar"
    }

    for aliskanlik in aliskanliklar:

        aliskanlik_id = aliskanlik["id"]

        secenekler.append(aliskanlik_id)

        etiketler[aliskanlik_id] = (
            f"{aliskanlik['ad']} "
            f"(ID: {aliskanlik_id})"
        )

    secim = st.selectbox(
        "Görüntülenecek alışkanlık",
        secenekler,
        format_func=lambda x: etiketler[x],
        key=anahtar
    )

    if secim == 0:

        return aliskanliklar

    secili = []

    for aliskanlik in aliskanliklar:

        if aliskanlik["id"] == secim:
            secili.append(aliskanlik)

    return secili


# Günlük tamamlama butonu
def tamamlama_butonu(aliskanlik, konum):

    aliskanlik_id = aliskanlik["id"]

    gunler = aliskanlik["tamamlanan_gunler"]

    if str(bugun) in gunler:

        st.success("Bugünkü hedef tamamlandı.")

        st.button(
            "✓ Bugün tamamlandı",
            key=f"tamamla_{konum}_{aliskanlik_id}",
            disabled=True,
            width="stretch"
        )

    else:

        st.warning("Bugünkü hedef bekliyor.")

        if st.button(
            "✓ Hedefimi tamamladım",
            key=f"tamamla_{konum}_{aliskanlik_id}",
            type="primary",
            width="stretch"
        ):

            islem_yap(
                aliskanlik_tamamla,
                aliskanliklar,
                aliskanlik_id
            )


# Son 7 günlük renkli alışkanlık kutuları
def haftalik_gorunum(aliskanlik):

    baslangic = date.fromisoformat(
        aliskanlik["baslangic_tarihi"]
    )

    gunler = aliskanlik["tamamlanan_gunler"]

    sutunlar = st.columns(7)

    for i in range(7):

        tarih = bugun - timedelta(days=6 - i)

        if tarih < baslangic:

            renk = "#334155"
            simge = "–"
            durum = "Aktif değil"

        elif str(tarih) in gunler:

            renk = "#166534"
            simge = "✓"
            durum = "Tamamlandı"

        elif tarih == bugun:

            renk = "#92400e"
            simge = "•"
            durum = "Bekliyor"

        else:

            renk = "#991b1b"
            simge = "×"
            durum = "Kaçırıldı"

        with sutunlar[i]:

            st.caption(
                gun_adlari[tarih.weekday()]
            )

            st.markdown(
                f"""
                <div class="day-box"
                     title="{durum}"
                     style="background-color:{renk};">
                    {simge}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.caption(tarih.strftime("%d.%m"))

    st.caption(
        "🟢 Tamamlandı · 🔴 Kaçırıldı · "
        "🟡 Bekliyor · ⚪ Aktif değil"
    )


# Günlük performans sütun grafiği
def performans_grafigi(veriler):

    aktif_veriler = veriler[
        veriler["Aktif alışkanlık"] > 0
    ].copy()

    if aktif_veriler.empty:

        st.info("Henüz yeterli veri bulunmuyor.")
        return

    grafik = alt.Chart(
        aktif_veriler
    ).transform_fold(

        ["Tamamlanan", "Tamamlanmayan"],
        as_=["Durum", "Hedef sayısı"]

    ).mark_bar(

        cornerRadiusTopLeft=3,
        cornerRadiusTopRight=3

    ).encode(

        x=alt.X(
            "Tarih:T",
            title=None,
            timeUnit="yearmonthdate",
            axis=alt.Axis(format="%d.%m")
        ),

        y=alt.Y(
            "Hedef sayısı:Q",
            title="Hedef sayısı"
        ),

        color=alt.Color(
            "Durum:N",
            scale=alt.Scale(
                domain=[
                    "Tamamlanan",
                    "Tamamlanmayan"
                ],
                range=[
                    "#22c55e",
                    "#475569"
                ]
            ),
            legend=alt.Legend(
                title=None,
                orient="bottom"
            )
        ),

        tooltip=[
            alt.Tooltip(
                "Tarih:T",
                format="%d.%m.%Y"
            ),
            "Durum:N",
            "Hedef sayısı:Q"
        ]

    ).properties(height=280)

    st.altair_chart(
        grafik,
        width="stretch"
    )


# ==========================================
# 5. SOL NAVİGASYON MENÜSÜ
# ==========================================

with st.sidebar:

    st.markdown("""
        <div class="brand">
            🔥 Streak<span
                class="brand-accent">Lab</span>
        </div>

        <div class="brand-subtitle">
            DISCIPLINE. CONSISTENCY. GROWTH.
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("MENÜ")

    sayfa = st.radio(
        "Navigasyon",
        [
            "🏠 Ana Sayfa",
            "📋 Alışkanlıklarım",
            "📅 Takvim",
            "📊 İstatistikler",
            "ℹ️ Hakkında"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("➕ Yeni alışkanlık")

    with st.form(
        "aliskanlik_ekleme_formu",
        clear_on_submit=True
    ):

        ad = st.text_input(
            "Alışkanlık adı",
            placeholder="Örn. Kitap okuma"
        )

        aciklama = st.text_area(
            "Açıklama",
            placeholder="Örn. Her gün 20 sayfa"
        )

        ekle_butonu = st.form_submit_button(
            "Alışkanlık oluştur",
            type="primary",
            width="stretch"
        )

        if ekle_butonu:

            islem_yap(
                aliskanlik_ekle,
                aliskanliklar,
                ad,
                aciklama
            )

    st.divider()

    st.caption("STREAKLAB • V1.0")
    st.caption(tarih_metni)
    st.caption("Python & Streamlit")


# Başarılı işlem mesajları
if "islem_mesaji" in st.session_state:

    st.success(st.session_state["islem_mesaji"])

    del st.session_state["islem_mesaji"]


# ==========================================
# 6. ANA SAYFA
# ==========================================

if sayfa == "🏠 Ana Sayfa":

    sayfa_basligi(
        "GÜNLÜK PERFORMANS • " + tarih_metni,
        "Bugün de devam et! 🔥",
        "Küçük alışkanlıklar, büyük değişimler."
    )

    performans = genel_performans_hesapla()

    s1, s2, s3, s4 = st.columns(4)

    with s1:

        metrik_karti(
            "Aktif alışkanlık",
            performans["toplam"],
            "📋",
            "#f8fafc"
        )

    with s2:

        metrik_karti(
            "Bugün tamamlanan",
            f"{performans['tamamlanan']}/"
            f"{performans['toplam']}",
            "🎯",
            "#4ade80"
        )

    with s3:

        metrik_karti(
            "En iyi seri",
            f"{performans['en_iyi_seri']} gün",
            "🔥",
            "#fb923c"
        )

    with s4:

        metrik_karti(
            "Ortalama başarı",
            f"%{performans['ortalama_basari']}",
            "📈",
            "#38bdf8"
        )

    # Günlük ilerleme alanı
    with st.container(border=True):

        st.subheader("Günlük hedef ilerlemesi")

        st.markdown(
            f"""
            <div style="
                color:#4ade80;
                font-size:36px;
                font-weight:800;">
                %{performans['ilerleme'] * 100:.1f}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(performans["ilerleme"])

        kalan = (
            performans["toplam"]
            - performans["tamamlanan"]
        )

        if performans["toplam"] == 0:

            st.info(
                "Başlamak için bir alışkanlık oluştur."
            )

        elif kalan == 0:

            st.success(
                "🎉 Tebrikler! Bugünkü bütün "
                "hedeflerini tamamladın."
            )

        else:

            st.caption(
                f"Bugün tamamlaman gereken "
                f"{kalan} hedef kaldı."
            )

    st.divider()

    # Bugünkü hedefler
    st.header("🎯 Bugünkü hedefler")

    if not aliskanliklar:

        st.info("Henüz alışkanlık bulunmuyor.")

    for aliskanlik in aliskanliklar:

        with st.container(border=True):

            sol, sag = st.columns([3, 2])

            with sol:

                st.subheader(aliskanlik["ad"])

                st.caption(aliskanlik["aciklama"])

                guncel = guncel_streak_hesapla(
                    aliskanlik["tamamlanan_gunler"],
                    bugun
                )

                st.write(
                    f"🔥 Güncel seri: **{guncel} gün**"
                )

            with sag:

                tamamlama_butonu(
                    aliskanlik,
                    "ana_sayfa"
                )

    st.divider()

    # Haftalık performans
    st.header("📊 Haftalık performans")

    if aliskanliklar:

        haftalik_veriler = gunluk_verileri_olustur(
            7,
            aliskanliklar
        )

        performans_grafigi(haftalik_veriler)

        st.caption(
            "Bugünün tamamlanmayan hedefleri "
            "gün sonuna kadar beklemededir."
        )

    else:

        st.info("Grafik için alışkanlık oluştur.")


# ==========================================
# 7. ALIŞKANLIKLARIM
# ==========================================

elif sayfa == "📋 Alışkanlıklarım":

    sayfa_basligi(
        "HABIT MANAGEMENT",
        "Alışkanlıklarım",
        "Hedeflerini yönet, ilerlemeni takip et."
    )

    if not aliskanliklar:

        st.info("Henüz alışkanlık bulunmamaktadır.")

    else:

        st.caption(
            f"Toplam {len(aliskanliklar)} aktif alışkanlık"
        )

        for aliskanlik in aliskanliklar:

            aliskanlik_id = aliskanlik["id"]

            gunler = aliskanlik["tamamlanan_gunler"]

            guncel = guncel_streak_hesapla(
                gunler,
                bugun
            )

            en_uzun = en_uzun_streak_hesapla(
                gunler
            )

            istatistik = istatistik_hesapla(
                aliskanlik,
                bugun
            )

            haftalik = haftalik_basari_hesapla(
                aliskanlik,
                bugun
            )

            with st.container(border=True):

                st.subheader(aliskanlik["ad"])

                st.caption(aliskanlik["aciklama"])

                baslangic = date.fromisoformat(
                    aliskanlik["baslangic_tarihi"]
                )

                st.caption(
                    "Başlangıç: "
                    + baslangic.strftime("%d.%m.%Y")
                )

                s1, s2, s3 = st.columns(3)

                with s1:

                    metrik_karti(
                        "Güncel seri",
                        f"{guncel} gün",
                        "🔥",
                        "#fb923c"
                    )

                with s2:

                    metrik_karti(
                        "En uzun seri",
                        f"{en_uzun} gün",
                        "🏆",
                        "#fbbf24"
                    )

                with s3:

                    metrik_karti(
                        "Başarı oranı",
                        f"%{istatistik['basari_orani']}",
                        "📈",
                        "#4ade80"
                    )

                s4, s5, s6 = st.columns(3)

                s4.metric(
                    "Toplam gün",
                    istatistik["toplam_gun"]
                )

                s5.metric(
                    "Tamamlanan",
                    istatistik["tamamlanan_gun"]
                )

                s6.metric(
                    "Kaçırılan",
                    istatistik["kacirilan_gun"]
                )

                st.write(
                    f"**Haftalık başarı: %{haftalik}**"
                )

                st.progress(haftalik / 100)

                st.divider()

                st.write("**Son 7 günlük aktivite**")

                haftalik_gorunum(aliskanlik)

                st.divider()

                tamamlama_butonu(
                    aliskanlik,
                    "aliskanliklar"
                )

                # Alışkanlık düzenleme
                with st.expander(
                    "✏️ Alışkanlığı düzenle"
                ):

                    with st.form(
                        f"guncelle_{aliskanlik_id}"
                    ):

                        yeni_ad = st.text_input(
                            "Alışkanlık adı",
                            value=aliskanlik["ad"],
                            key=f"ad_{aliskanlik_id}"
                        )

                        yeni_aciklama = st.text_area(
                            "Açıklama",
                            value=aliskanlik["aciklama"],
                            key=f"aciklama_{aliskanlik_id}"
                        )

                        guncelle = st.form_submit_button(
                            "Değişiklikleri kaydet",
                            width="stretch"
                        )

                        if guncelle:

                            islem_yap(
                                aliskanlik_guncelle,
                                aliskanliklar,
                                aliskanlik_id,
                                yeni_ad,
                                yeni_aciklama
                            )

                # Alışkanlık silme
                with st.expander(
                    "🗑️ Alışkanlığı sil"
                ):

                    st.warning(
                        "Alışkanlık ve geçmiş kayıtları "
                        "kalıcı olarak silinecektir."
                    )

                    onay = st.checkbox(
                        "Silme işlemini onaylıyorum.",
                        key=f"onay_{aliskanlik_id}"
                    )

                    if st.button(
                        "Alışkanlığı sil",
                        key=f"sil_{aliskanlik_id}",
                        disabled=not onay,
                        width="stretch"
                    ):

                        islem_yap(
                            aliskanlik_sil,
                            aliskanliklar,
                            aliskanlik_id
                        )

                # Tamamlanma geçmişi
                with st.expander(
                    "📅 Tamamlanma geçmişi"
                ):

                    if not gunler:

                        st.info(
                            "Henüz tamamlanma kaydı yok."
                        )

                    else:

                        for gun in sorted(
                            gunler,
                            reverse=True
                        ):

                            st.write(
                                "✅ "
                                + date.fromisoformat(
                                    gun
                                ).strftime("%d.%m.%Y")
                            )


# ==========================================
# 8. TAKVİM VE ISI HARİTASI
# ==========================================

elif sayfa == "📅 Takvim":

    sayfa_basligi(
        "ACTIVITY CALENDAR",
        "Alışkanlık takvimi",
        "Her kutu bir günü, her renk ilerlemeni temsil eder."
    )

    if not aliskanliklar:

        st.info("Henüz alışkanlık bulunmamaktadır.")

    else:

        secili_aliskanliklar = aliskanlik_secimi(
            "takvim_secimi"
        )

        takvim_verisi = gunluk_verileri_olustur(
            90,
            secili_aliskanliklar
        )

        takvim_verisi["Gün"] = (
            takvim_verisi["Tarih"].apply(
                lambda tarih:
                gun_adlari[tarih.weekday()]
            )
        )

        takvim_verisi["Hafta"] = (
            takvim_verisi["Tarih"].apply(
                lambda tarih: str(
                    tarih - timedelta(
                        days=tarih.weekday()
                    )
                )
            )
        )

        renk_seviyeleri = []

        for _, satir in takvim_verisi.iterrows():

            if satir["Aktif alışkanlık"] == 0:

                seviye = "Aktif değil"

            elif satir["Başarı oranı"] == 0:

                seviye = "%0"

            elif satir["Başarı oranı"] <= 25:

                seviye = "%1-25"

            elif satir["Başarı oranı"] <= 50:

                seviye = "%26-50"

            elif satir["Başarı oranı"] <= 75:

                seviye = "%51-75"

            else:

                seviye = "%76-100"

            renk_seviyeleri.append(seviye)

        takvim_verisi["Aktivite"] = renk_seviyeleri

        # GitHub tarzı ısı haritası
        with st.container(border=True):

            st.subheader("Son 90 günlük aktivite")

            heatmap = alt.Chart(
                takvim_verisi
            ).mark_rect(

                cornerRadius=4,
                stroke="#0b1120",
                strokeWidth=3

            ).encode(

                x=alt.X(
                    "Hafta:O",
                    title="Hafta başlangıcı",
                    sort="ascending",
                    axis=alt.Axis(
                        labelAngle=-45,
                        labelFontSize=10
                    )
                ),

                y=alt.Y(
                    "Gün:O",
                    title=None,
                    sort=gun_adlari
                ),

                color=alt.Color(
                    "Aktivite:N",
                    title="Başarı seviyesi",

                    scale=alt.Scale(

                        domain=[
                            "Aktif değil",
                            "%0",
                            "%1-25",
                            "%26-50",
                            "%51-75",
                            "%76-100"
                        ],

                        range=[
                            "#334155",
                            "#475569",
                            "#14532d",
                            "#166534",
                            "#22c55e",
                            "#86efac"
                        ]
                    ),

                    legend=alt.Legend(
                        orient="bottom"
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Tarih:T",
                        format="%d.%m.%Y"
                    ),
                    "Aktif alışkanlık:Q",
                    "Tamamlanan:Q",
                    alt.Tooltip(
                        "Başarı oranı:Q",
                        format=".2f"
                    )
                ]

            ).properties(
                height=alt.Step(30)
            )

            st.altair_chart(
                heatmap,
                width="stretch"
            )

            st.caption(
                "Açık yeşil tonları daha yüksek "
                "başarı oranını gösterir."
            )

            st.caption(
                "Başlangıç tarihinden önceki günler "
                "aktif olmayan günlerdir."
            )

        # Takvim istatistikleri
        toplam_tamamlanan = int(
            takvim_verisi["Tamamlanan"].sum()
        )

        aktif_gunler = takvim_verisi[
            takvim_verisi["Aktif alışkanlık"] > 0
        ]

        basarili_gunler = takvim_verisi[
            takvim_verisi["Tamamlanan"] > 0
        ]

        tam_basari_gunleri = takvim_verisi[
            takvim_verisi["Başarı oranı"] == 100
        ]

        s1, s2, s3, s4 = st.columns(4)

        with s1:

            metrik_karti(
                "Aktif gün",
                len(aktif_gunler),
                "📅",
                "#38bdf8"
            )

        with s2:

            metrik_karti(
                "Toplam tamamlama",
                toplam_tamamlanan,
                "✅",
                "#4ade80"
            )

        with s3:

            metrik_karti(
                "En az bir hedef tamamlanan gün",
                len(basarili_gunler),
                "🎯",
                "#fb923c"
            )

        with s4:

            metrik_karti(
                "Tam başarılı gün",
                len(tam_basari_gunleri),
                "🏆",
                "#fbbf24"
            )

        with st.expander("Günlük kayıt tablosu"):

            st.dataframe(
                takvim_verisi[
                    [
                        "Tarih",
                        "Aktif alışkanlık",
                        "Tamamlanan",
                        "Tamamlanmayan",
                        "Başarı oranı"
                    ]
                ].sort_values(
                    "Tarih",
                    ascending=False
                ),
                hide_index=True,
                width="stretch"
            )


# ==========================================
# 9. İSTATİSTİKLER
# ==========================================

elif sayfa == "📊 İstatistikler":

    sayfa_basligi(
        "PERFORMANCE ANALYTICS",
        "Performans analizi",
        "Verilerini incele, gelişimini ölç, daha iyiye ulaş."
    )

    if not aliskanliklar:

        st.info(
            "Analiz için alışkanlık oluşturmalısın."
        )

    else:

        sol, sag = st.columns(2)

        with sol:

            donem = st.selectbox(
                "Analiz dönemi",
                [7, 30, 90],
                format_func=lambda gun:
                f"Son {gun} gün"
            )

        with sag:

            secili_aliskanliklar = aliskanlik_secimi(
                "istatistik_secimi"
            )

        analiz_verisi = gunluk_verileri_olustur(
            donem,
            secili_aliskanliklar
        )

        toplam_aktif = int(
            analiz_verisi["Aktif alışkanlık"].sum()
        )

        toplam_tamamlanan = int(
            analiz_verisi["Tamamlanan"].sum()
        )

        toplam_tamamlanmayan = int(
            analiz_verisi["Tamamlanmayan"].sum()
        )

        if toplam_aktif > 0:

            donem_basari = (
                toplam_tamamlanan / toplam_aktif
            ) * 100

        else:

            donem_basari = 0

        s1, s2, s3, s4 = st.columns(4)

        with s1:

            metrik_karti(
                "Toplam hedef",
                toplam_aktif,
                "🎯",
                "#f8fafc"
            )

        with s2:

            metrik_karti(
                "Tamamlanan",
                toplam_tamamlanan,
                "✅",
                "#4ade80"
            )

        with s3:

            metrik_karti(
                "Tamamlanmayan",
                toplam_tamamlanmayan,
                "📋",
                "#fb923c"
            )

        with s4:

            metrik_karti(
                "Dönem başarı oranı",
                f"%{donem_basari:.2f}",
                "📈",
                "#38bdf8"
            )

        st.caption(
            "Bugünkü tamamlanmayan hedefler, "
            "gün sonuna kadar kaçırılmış sayılmaz."
        )

        aktif_veriler = analiz_verisi[
            analiz_verisi["Aktif alışkanlık"] > 0
        ].copy()

        # Günlük başarı oranı trendi
        with st.container(border=True):

            st.subheader("📈 Başarı oranı trendi")

            trend = alt.Chart(
                aktif_veriler
            ).mark_line(

                point=True,
                color="#22c55e",
                strokeWidth=3

            ).encode(

                x=alt.X(
                    "Tarih:T",
                    title=None,
                    axis=alt.Axis(
                        format="%d.%m"
                    )
                ),

                y=alt.Y(
                    "Başarı oranı:Q",
                    title="Başarı oranı (%)",
                    scale=alt.Scale(
                        domain=[0, 100]
                    )
                ),

                tooltip=[
                    alt.Tooltip(
                        "Tarih:T",
                        format="%d.%m.%Y"
                    ),
                    alt.Tooltip(
                        "Başarı oranı:Q",
                        format=".2f"
                    ),
                    "Tamamlanan:Q",
                    "Aktif alışkanlık:Q"
                ]

            )

            alan = trend.mark_area(
                opacity=0.12,
                color="#22c55e",
                point=False
            )

            trend_grafigi = (
                alan + trend
            ).properties(height=300)

            st.altair_chart(
                trend_grafigi,
                width="stretch"
            )

        # Günlük tamamlanma grafiği
        with st.container(border=True):

            st.subheader(
                "📊 Günlük tamamlanma durumu"
            )

            performans_grafigi(analiz_verisi)

        st.divider()

        # Alışkanlık başarı karşılaştırması
        st.header("🏆 Performans sıralaması")

        karsilastirma = []

        for aliskanlik in secili_aliskanliklar:

            istatistik = istatistik_hesapla(
                aliskanlik,
                bugun
            )

            haftalik = haftalik_basari_hesapla(
                aliskanlik,
                bugun
            )

            guncel = guncel_streak_hesapla(
                aliskanlik["tamamlanan_gunler"],
                bugun
            )

            en_uzun = en_uzun_streak_hesapla(
                aliskanlik["tamamlanan_gunler"]
            )

            karsilastirma.append({

                "Alışkanlık": (
                    f"{aliskanlik['ad']} "
                    f"(ID: {aliskanlik['id']})"
                ),

                "Genel başarı (%)":
                    istatistik["basari_orani"],

                "Haftalık başarı (%)":
                    haftalik,

                "Güncel seri":
                    guncel,

                "En uzun seri":
                    en_uzun,

                "Tamamlanan gün":
                    istatistik["tamamlanan_gun"],

                "Kaçırılan gün":
                    istatistik["kacirilan_gun"]
            })

        karsilastirma_df = pd.DataFrame(
            karsilastirma
        ).sort_values(
            "Genel başarı (%)",
            ascending=False
        )

        st.caption(
            "Sıralama, seçili alışkanlıkların "
            "başlangıçtan bugüne genel başarısını gösterir. "
            "Dönem filtresinden bağımsızdır."
        )

        # Başarı sıralaması kartları
        with st.container(border=True):

            for sira, (_, satir) in enumerate(
                karsilastirma_df.iterrows(),
                start=1
            ):

                if sira == 1:
                    simge = "🥇"

                elif sira == 2:
                    simge = "🥈"

                elif sira == 3:
                    simge = "🥉"

                else:
                    simge = str(sira) + "."

                st.write(
                    f"{simge} "
                    f"**{satir['Alışkanlık']}** — "
                    f"%{satir['Genel başarı (%)']:.2f}"
                )

                st.progress(
                    float(
                        satir["Genel başarı (%)"]
                    ) / 100
                )

        # Başarı karşılaştırma grafiği
        with st.container(border=True):

            st.subheader(
                "Başarı oranlarının karşılaştırılması"
            )

            karsilastirma_grafigi = alt.Chart(
                karsilastirma_df
            ).mark_bar(

                cornerRadiusEnd=6,
                color="#22c55e"

            ).encode(

                x=alt.X(
                    "Genel başarı (%):Q",
                    title="Başarı oranı (%)",
                    scale=alt.Scale(
                        domain=[0, 100]
                    )
                ),

                y=alt.Y(
                    "Alışkanlık:N",
                    sort="-x",
                    title=None
                ),

                tooltip=[
                    "Alışkanlık:N",
                    "Genel başarı (%):Q",
                    "Haftalık başarı (%):Q",
                    "Güncel seri:Q",
                    "En uzun seri:Q"
                ]

            ).properties(
                height=alt.Step(45)
            )

            st.altair_chart(
                karsilastirma_grafigi,
                width="stretch"
            )

        st.divider()

        # İstatistik tablosu
        st.header("📑 Detaylı istatistikler")

        st.dataframe(
            karsilastirma_df,
            hide_index=True,
            width="stretch"
        )

        csv = karsilastirma_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="📥 İstatistik raporunu indir (CSV)",
            data=csv,
            file_name="streaklab_istatistikler.csv",
            mime="text/csv",
            width="stretch"
        )

        with st.expander(
            "Günlük performans verileri"
        ):

            st.dataframe(
                analiz_verisi.sort_values(
                    "Tarih",
                    ascending=False
                ),
                hide_index=True,
                width="stretch"
            )


# ==========================================
# 10. HAKKINDA
# ==========================================

elif sayfa == "ℹ️ Hakkında":

    sayfa_basligi(
        "ABOUT THE PROJECT",
        "StreakLab hakkında",
        "Discipline. Consistency. Growth."
    )

    with st.container(border=True):

        st.header(
            "Python ile Alışkanlık Takip ve "
            "Devamlılık Hesaplama Uygulaması"
        )

        st.write("""
        StreakLab; günlük alışkanlıkların yönetilmesi,
        tamamlanma kayıtlarının saklanması,
        devamlılık serilerinin hesaplanması
        ve kullanıcı performansının istatistiksel
        olarak değerlendirilmesi amacıyla
        geliştirilmiş Python tabanlı bir uygulamadır.
        """)

    with st.container(border=True):

        st.subheader("👨‍💻 Geliştirici")

        st.markdown("""
        ### Mehmet Berat Sıdal

        Hacettepe Üniversitesi

        Fen Fakültesi — İstatistik Bölümü

        Seçmeli Bilgisayar Programlama
        Dersi Dönem Projesi
        """)

    with st.container(border=True):

        st.subheader("🛠️ Kullanılan teknolojiler")

        s1, s2, s3 = st.columns(3)

        with s1:

            metrik_karti(
                "Programlama",
                "Python",
                "🐍",
                "#38bdf8"
            )

        with s2:

            metrik_karti(
                "Arayüz",
                "Streamlit",
                "💻",
                "#fb923c"
            )

        with s3:

            metrik_karti(
                "Veri depolama",
                "JSON",
                "📁",
                "#4ade80"
            )

        st.write(
            "Pandas · Altair · Datetime · CSS"
        )

    with st.container(border=True):

        st.subheader("📂 Modüler proje yapısı")

        st.code("""
StreakLab/
│
├── app.py
├── main.py
├── storage.py
├── habits.py
├── streak.py
├── data.json
├── id_counter.json
│
├── test_storage.py
├── test_streak.py
├── test_dogrulama.py
└── test_istatistik.py
        """, language="text")

        st.markdown("""
        - **app.py:** Görsel kullanıcı arayüzü
        - **main.py:** Terminal tabanlı kullanıcı arayüzü
        - **storage.py:** Veri kaydetme ve yükleme
        - **habits.py:** Alışkanlık yönetimi
        - **streak.py:** Streak ve istatistik algoritmaları
        - **data.json:** Alışkanlık kayıtları
        - **id_counter.json:** Benzersiz ID yönetimi
        """)

    with st.container(border=True):

        st.subheader("📐 İstatistiksel yöntemler")

        st.write("**Genel başarı oranı**")

        st.latex(
            r"B=\frac{T}{G}\times 100"
        )

        st.write("""
        T: Tamamlanan gün sayısı

        G: Başlangıçtan bugüne toplam gün sayısı
        """)

        st.divider()

        st.write("**Haftalık başarı oranı**")

        st.latex(
            r"B_7=\frac{T_7}{G_7}\times 100"
        )

        st.write("""
        T₇: Son 7 günde tamamlanan gün sayısı

        G₇: Son 7 gündeki aktif gün sayısı
        """)

        st.divider()

        st.write("**Günlük performans oranı**")

        st.latex(
            r"P_t=\frac{T_t}{A_t}\times 100"
        )

        st.write("""
        Tₜ: İlgili tarihte tamamlanan alışkanlık sayısı

        Aₜ: İlgili tarihte aktif alışkanlık sayısı
        """)

        st.divider()

        st.write("**Dönemsel başarı oranı**")

        st.latex(
            r"P=\frac{\sum_t T_t}"
            r"{\sum_t A_t}\times 100"
        )

        st.write("""
        Güncel ve en uzun streak değerleri,
        Python döngüleri, tarih işlemleri ve
        koşullu ifadeler kullanılarak
        hesaplanmaktadır.
        """)

    with st.container(border=True):

        st.subheader("📚 Kullanılan Python yapıları")

        st.markdown("""
        - Listeler ve sözlükler
        - For ve while döngüleri
        - Koşullu ifadeler
        - Fonksiyonlar
        - Modüler programlama
        - Dosya işlemleri
        - Hata yönetimi
        - Veri doğrulama
        - Otomatik yazılım testleri
        """)

    with st.container(border=True):

        st.subheader("🧪 Yazılım testleri")

        t1, t2, t3 = st.columns(3)

        with t1:

            metrik_karti(
                "Otomatik test",
                28,
                "🧪",
                "#38bdf8"
            )

        with t2:

            metrik_karti(
                "Manuel kontrol",
                35,
                "💻",
                "#fb923c"
            )

        with t3:

            metrik_karti(
                "Başarılı kontrol",
                63,
                "✅",
                "#4ade80"
            )

        st.success(
            "28 otomatik test ve 35 manuel test "
            "kontrolü başarıyla tamamlanmıştır."
        )

        st.caption(
            "Testler; Python altyapısını, veri doğrulamayı, "
            "streak algoritmalarını, istatistiksel hesaplamaları, "
            "kullanıcı arayüzünü ve görselleştirmeleri kapsamaktadır."
        )


# ==========================================
# 11. ALT BİLGİ
# ==========================================

st.divider()

st.markdown("""
<div class="footer">

    🔥 StreakLab © 2026<br>

    Mehmet Berat Sıdal<br>

    Discipline. Consistency. Growth.

</div>
""", unsafe_allow_html=True)
