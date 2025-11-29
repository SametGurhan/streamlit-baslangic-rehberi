import streamlit as st
import pandas as pd
import numpy as np
from st_aggrid import AgGrid, GridOptionsBuilder

# Sayfa Yapılandırması
st.set_page_config(layout="wide", page_title="Streamlit AgGrid Örneği")

st.title("📊 Gelişmiş Grafik ve Tablo (AgGrid) Entegrasyonu")
st.markdown("---")

# --- 1. Veri Hazırlığı ---
# Rastgele veri oluşturma
@st.cache_data
def load_data():
    """Hızlı yükleme için veriyi önbelleğe alır."""
    # 100 satır, 4 sütunlu rastgele veri
    data = np.random.randn(100, 4)
    df = pd.DataFrame(data, columns=['A_Değeri', 'B_Değeri', 'C_Değeri', 'D_Değeri'])
    # Harita için enlem/boylam sütunları (Örn: San Francisco bölgesi)
    df['lat'] = np.random.randn(100) / 50 + 37.76
    df['lon'] = np.random.randn(100) / 50 - 122.4
    return df

df = load_data()

# Kullanıcının kaç satır görmek istediğini belirleme (Girdi Kontrolü)
satir_sayisi = st.sidebar.slider(
    "Grafikte Gösterilecek Satır Sayısı:",
    min_value=10, 
    max_value=100, 
    value=50, 
    step=10
)

st.header("1. Basit Çizgi Grafiği")
st.markdown("**(Kullanıcının seçtiği satır sayısına göre değişir)**")

# Elinizdeki koda benzer şekilde df.head() kullanarak ilk N satırı grafikte gösteriyoruz.
st.line_chart(df[['A_Değeri', 'B_Değeri']].head(satir_sayisi)) 
# 
st.markdown("---")

# --- 2. Gelişmiş Tablo (AgGrid) Kullanımı ---
st.header("2. Sürükle Bırak Özellikli Tablo (AgGrid)")
st.markdown("💡 **Sütun başlıklarını** sürükleyip bırakarak **sıralamayı** veya **gruplamayı** değiştirebilirsiniz.")

# AgGrid için yapılandırma oluşturma
gb = GridOptionsBuilder.from_dataframe(df)

# Sürükle-bırak (Row Grouping) ve Filtreleme özelliklerini etkinleştirme
gb.configure_grid_options(enable_grid_core=True)
gb.configure_columns(df.columns.tolist(), editable=False, enableRowGroup=True, enablePivot=True, enableValue=True)
gb.configure_selection(selection_mode="multiple", use_checkbox=True)

gridOptions = gb.build()

# AgGrid bileşenini uygulamaya ekleme
grid_response = AgGrid(
    df,
    gridOptions=gridOptions,
    data_return_mode='AS_INPUT', 
    update_mode='MODEL_CHANGED', 
    fit_columns_on_grid_load=False,
    allow_unsafe_jscode=True, # JavaScript çalıştırmaya izin verir (AgGrid için gerekli)
    enable_enterprise_modules=False,
    height=350, 
    width='100%',
    reload_data=True
)

st.write("---")

# --- 3. Harita (Opsiyonel) ---
st.header("3. Opsiyonel Harita Görünümü")

# Haritayı Göster onay kutusu (Elinizdeki koda benzer yapı)
if st.checkbox("Haritayı Göster"):
    st.map(df[['lat', 'lon']])
    #