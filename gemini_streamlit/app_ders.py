import streamlit as st
import pandas as pd
import numpy as np
#başlık ve metinler
st.title("Bu ilk ders uygulamam")
st.write("Streamlit ile web uygulamaları geliştirmek çok kolay!")
#Magic Command ile sadece değişkeni yazmak yeterlidir
x=10
"x değişkeninin değeri:", x

st.header("Header - Veri Analizi")

#rastgele bir veri seti oluşturalım
df=pd.DataFrame(
    np.random.randn(10,3),
    columns=[' A',' B',' C']
)

#Metrik Gösterimi
st.metric(label="Sıcaklık", value="25 °C", delta="+1.5 °C")

#Veri çerçevesini gösterme
st.subheader("Subheader - Ham Veri Tablosu")
st.dataframe(df.style.highlight_max(axis=0)) #En yüksek değerleri vurgular

st.header("2.Etkileşim Alanı")
#Slider (Kaydırıcı)
satir_sayisi = st.slider("Kaç satır görmek istersiniz?", min_value=1, max_value=10, value=5, step=1)    

#Button (Buton)
if(st.button("Rastgele Veri Üret")):
   #Bu blok butona tıklandığında çalışır
   st.success("Veri Başarıyla Güncellendi!")

#Seçilen satır sayısına göre veri gösterimi
st.write(f"İlk {satir_sayisi} satır gösteriliyor:")
st.dataframe(df.head(satir_sayisi))

#Görselleştirme
st.header("3. Grafik Gösterimi")
#Basit bir çizgi grafiği
st.line_chart(df.head(satir_sayisi))

#Opsiyonel harita gösterimi(eğer enlem/boylam verisi eklenirse)
map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
    columns=['lat', 'lon'])

if st.checkbox("Harita Göster"):
    st.map(map_data)
