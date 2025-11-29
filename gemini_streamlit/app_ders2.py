import streamlit as st
import pandas as pd
import numpy as np

# Sayfa Yapılandırması
st.set_page_config(page_title="Veri Analizi Paneli", layout="wide")

#---Sidebar (Yan panelimiz)---
st.sidebar.header("İşlemler")
st.sidebar.subheader("Filtreler")
kullaici_adi=st.sidebar.text_input("Adınızı Giriniz:", "Ziyaretçi")
st.sidebar.write(f"Hoşgeldiniz, **{kullaici_adi}**!")
st.sidebar.subheader("Veri Analizi")
#Ana Alan
st.title("📈 Kişisel Veri Paneli")
st.write(f"Burası Ana Panel Kısmıdır. Sidebar değil ..! Hoşgeldin, **{kullaici_adi}**!")

col1, col2 = st.columns(2) #Ekranı ikiye bölme

with col1:
    st.info("Bu sol sütun.")
    chart_type = st.radio("Grafik Türü Seçin: ", ['Çizgi', 'Bar'])
with col2:
    st.warning("Bu sağ sütun.")
    veri_buyuklugu = st.slider("Veri Büyüklüğü", 100 , 10 ,50)

#---Veri Üretimi ve Görselleştirme---
data=pd.DataFrame(np.random.randn(veri_buyuklugu,3),columns=["A","B","C"])
st.divider() #Yatay ayırıcı çizgi

tab1,tab2 =st.tabs(["📈 Grafik"," 📄Veri"])
with tab1:
    st.subheader(f"{chart_type} Grafiği")
    if chart_type=="Çizgi":
        st.line_chart(data)
    else:
        st.bar_chart(data)

with tab2:
    st.subheader("Ham Veri")
    st.dataframe(data)


st.header("1.Seçim Araçları")
#a) Checkbox (Onay kutusu) :Genelde Göster/gizle işlemlerinde kullanılır
if st.checkbox("Detayları Göster"):
    st.write("Gizli Detay Buradaydı !.Checkbox Aktif.")
#b) Radio Button (Radyo Butonu) :Tek seçimlik işlemler için kullanılır
cinsiyet=st.radio("Cinsiyet Seçiniz:",["Erkek","Kadın","Belirtmek İstemiyorum"])
st.write(f"Seçiminiz: **{cinsiyet}**")
#c) Selectbox (Açılır Menü) :Birden fazla seçenek arasından tek seçimlik işlemler için kullanılır
# 81 İl Listesi (Python Listesi Olarak)
iller = [
    "Adana", "Adıyaman", "Afyonkarahisar", "Ağrı", "Aksaray", "Amasya", "Ankara", "Antalya", "Ardahan", "Artvin", "Aydın",
    "Balıkesir", "Bartın", "Batman", "Bayburt", "Bilecik", "Bingöl", "Bitlis", "Bolu", "Burdur", "Bursa", "Çanakkale",
    "Çankırı", "Çorum", "Denizli", "Diyarbakır", "Düzce", "Edirne", "Elazığ", "Erzincan", "Erzurum", "Eskişehir",
    "Gaziantep", "Giresun", "Gümüşhane", "Hakkari", "Hatay", "Iğdır", "Isparta", "İstanbul", "İzmir", "Kahramanmaraş",
    "Karabük", "Karaman", "Kars", "Kastamonu", "Kayseri", "Kilis", "Kırıkkale", "Kırklareli", "Kırşehir", "Kocaeli",
    "Konya", "Kütahya", "Malatya", "Manisa", "Mardin", "Mersin", "Muğla", "Muş", "Nevşehir", "Niğde", "Ordu", "Osmaniye",
    "Rize", "Sakarya", "Samsun", "Şanlıurfa", "Siirt", "Sinop", "Sivas", "Şırnak", "Tekirdağ", "Tokat", "Trabzon",
    "Tunceli", "Uşak", "Van", "Yalova", "Yozgat", "Zonguldak"
]
sehir=st.selectbox("Şehir Seçiniz:",iller)
st.write(f"Seçilen Şehir: **{sehir}**")

#d) Multiselect (Çoklu Seçim Kutusu) :Birden fazla seçenek arasından çoklu seçim işlemleri için kullanılır


# 1. HAFIZA AYARLARI (Session State)
# Eğer daha önce tanımlanmadıysa, hobi listesini hafızaya alalım.
if 'tum_secenekler' not in st.session_state:
    st.session_state.tum_secenekler = ["Kodlama", "Spor", "Müzik", "Kitap Okuma", "Seyahat", "Diğer"]

# Seçilenleri de hafızada tutalım
if 'secilenler' not in st.session_state:
    st.session_state.secilenler = []

# 2. FONKSİYON: Yeni hobi ekleme işini yapan makine
def hobi_ekle():
    # Yazılan yazıyı al
    yeni_veri = st.session_state.yeni_hobi_input.strip() # .strip() baştaki/sondaki boşlukları siler
    
    if yeni_veri: # Eğer kutu boş değilse
        # Eğer bu hobi listede yoksa listeye ekle
        if yeni_veri not in st.session_state.tum_secenekler:
            st.session_state.tum_secenekler.append(yeni_veri)
        
        # Seçilenler listesine de ekle (kutuda seçili gözüksün diye)
        if yeni_veri not in st.session_state.secilenler:
            st.session_state.secilenler.append(yeni_veri)
        
        # Kutunun içini temizle (bir sonraki için hazır olsun)
        st.session_state.yeni_hobi_input = ""

# 3. MULTISELECT (ÇOKLU SEÇİM)
# key='secilenler' diyerek bu kutuyu hafızadaki 'secilenler' listesine bağladık.
st.multiselect(
    "Hobilerinizi Seçiniz:",
    options=st.session_state.tum_secenekler,
    key='secilenler' 
)

# 4. "DİĞER" KONTROLÜ
if "Diğer" in st.session_state.secilenler:
    st.info("Aşağıya yeni hobinizi yazıp ENTER tuşuna basınız.")
    
    # Text input
    # on_change=hobi_ekle : Enter'a basıldığında 'hobi_ekle' fonksiyonuna git demek.
    st.text_input(
        "Diğer Hobinizi Belirtiniz:", 
        key="yeni_hobi_input", 
        on_change=hobi_ekle
    )

# 5. SONUÇLARI GÖSTER
# "Diğer" yazısını çıktıdan temizleyerek gösterelim
temiz_liste = [h for h in st.session_state.secilenler if h != "Diğer"]
st.write(f"Kaydedilen Hobiler: **{', '.join(temiz_liste)}**")

#4) Veri Girişi Araçları
#a)text Input (Metin Girişi)
isim=st.text_input("İsminizi Giriniz:",placeholder="Örn: Ali Veli")

#b) Number Input (Sayısal Giriş)
boy=st.number_input("Boyunuzu Giriniz (cm):",min_value=50, max_value=250, value=170)

#c) text Area (Metin Alanı)
yorum=st.text_area("Yorumunuz:",placeholder="Buraya yorumunuzu yazabilirsiniz.")

#d) Date Input (Tarih Girişi)
dogum_tarihi=st.date_input("Doğum Tarihiniz:")
randevu_saati=st.time_input("Randevu Saati")

st.header("2.Slider ve Sayılar")
#a) Slider (Kaydırıcı)
sayi=st.slider("Bir sayı seçiniz:",min_value=0, max_value=100, value=25)

#b) Range Slider (Aralık Kaydırıcı)
fiyat_araligi=st.slider("Fiyat Aralığını Seçiniz:",0,10000,(1000,5000))
st.write(f"Bütçe: {fiyat_araligi[0]} TL - {fiyat_araligi[1]} TL arasında.")

#c)select Slider (Seçim Kaydırıcı)
seviye=st.select_slider("Deneyim Seviyesi Seçiniz:",options=["Başlangıç","Orta","İleri"],value="Orta")


st.header("4.Aksiyon ve Dosya")
#a)FileUploader (Dosya Yükleyici)
dosya=st.file_uploader("Bir CSV veya Excel dosyası yükleyiniz:",type=["csv","xlsx"])
if dosya is not None:
    st.success("Dosya başarıyla yüklendi!")
    try:
        if dosya.name.endswith('.csv'):
            df_dosya=pd.read_csv(dosya)
        else:
            df_dosya=pd.read_excel(dosya)
        st.dataframe(df_dosya)
    except Exception as e:
        st.error(f"Dosya okunurken bir hata oluştu: {e}")

#b) Button (Buton)
import streamlit as st

st.title("Buton Ortalama Örneği")

# 1. Ekranı 3 eşit parçaya bölüyoruz
col1, col2, col3 = st.columns(3)

# 2. Sadece ortadaki (col2) sütunu kullanıyoruz
with col2:
    if st.button("Butona Tıkla ve Hesapla"):        
        st.balloons() 
        st.write("İşlem Tamamlandı!")