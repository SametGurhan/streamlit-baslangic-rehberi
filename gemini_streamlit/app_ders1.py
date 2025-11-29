import streamlit as st
import pandas as pd
import numpy as np
from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode, DataReturnMode

# Sayfa yapılandırması
st.set_page_config(layout="wide", page_title="Kişisel Veri Paneli")

# --- Veri Hazırlığı ve Önbellekleme ---
@st.cache_data
def load_data():
    """Rastgele veri oluşturur ve performansı artırmak için önbelleğe alır."""
    np.random.seed(42) # Veriyi tutarlı hale getirir
    df_data = np.random.randn(50, 4)
    df = pd.DataFrame(df_data, columns=['Veri_A', 'Veri_B', 'Veri_C', 'Veri_D'])
    
    # Harita için enlem/boylam (Örnek şehir koordinatları)
    df['lat'] = np.random.randn(50) / 10 + 39.93 # Ankara civarı enlem
    df['lon'] = np.random.randn(50) / 10 + 32.86 # Ankara civarı boylam
    return df

df = load_data()

# --- Ana Başlık ve Giriş ---
st.title("📚 Kişisel Veri Paneli")
st.write("Bu uygulama, Streamlit'in temel widget'larını, gelişmiş grafik ve AgGrid tablo özelliklerini birleştirir.")

# --- Metrik Gösterimi ---
# Başlangıçtaki metric gösterimini koruyoruz
st.metric(label="Ortalama Veri A", value=f"{df['Veri_A'].mean():.2f}", delta="+0.15")

# --- Ana Alan (Sütun Düzeni) ---
st.header("1. Etkileşim ve Görselleştirme")

# Ekranı ikiye bölme
col1, col2 = st.columns([1, 2]) # Sol sütun dar, sağ sütun geniş

with col1:
    st.info("📊 Grafik Ayarları")
    
    # Grafik Türü Seçimi
    chart_type = st.radio(
        "Grafik Türü Seçin",
        ('Çizgi Grafiği', 'Bar Grafiği', 'Alan Grafiği')
    )
    
    # Kullanıcıdan Satır Sayısı Girdisi
    veri_buyuklugu = st.slider(
        "Veri Büyüklüğü (Gösterilecek Satır Sayısı)",
        min_value=3, 
        max_value=len(df), 
        value=10, 
        step=1
    )
    
    # Harita Kontrolü
    show_map = st.checkbox("Harita Konumlarını Göster", value=False)


with col2:
    st.warning(f"📈 {chart_type} Gösterimi (İlk {veri_buyuklugu} Satır)")
    
    # Seçilen satır sayısına göre veri setini hazırla
    chart_data = df[['Veri_A', 'Veri_B']].head(veri_buyuklugu)
    
    # Seçilen grafik türüne göre çizim yap
    if chart_type == 'Çizgi Grafiği':
        st.line_chart(chart_data, use_container_width=True)
    elif chart_type == 'Bar Grafiği':
        st.bar_chart(chart_data, use_container_width=True)
    elif chart_type == 'Alan Grafiği':
        st.area_chart(chart_data, use_container_width=True)
        
    # Harita gösterimi (seçiliyse)
    if show_map:
        st.subheader("Konum Haritası")
        st.map(df[['lat', 'lon']].head(veri_buyuklugu))


st.markdown("---")

# --- 2. Gelişmiş Tablo (AgGrid) Entegrasyonu ---
st.header("2. Gelişmiş AgGrid Tablosu (Sütun Sürükle-Bırak)")
st.info("💡 Tabloyu gruplamak veya sütun sırasını değiştirmek için sütun başlıklarını sürükleyip bırakabilirsiniz.")

# AgGrid için yapılandırma oluşturma
gb = GridOptionsBuilder.from_dataframe(df)

# Sütunları düzenlenebilir yap ve Gruplama/Pivot özelliklerini etkinleştir
gb.configure_columns(
    df.columns.tolist(), 
    editable=True, 
    enableRowGroup=True, # Satır gruplamayı etkinleştir
    enablePivot=True,    # Pivot tablo oluşturmayı etkinleştir
    enableValue=True     # Değerleri hesaplamayı etkinleştir
)

# Tablo temel özelliklerini etkinleştir
gb.configure_grid_options(
    enable_grid_core=True,
    rowGroupPanelShow='always' # Gruplama alanını her zaman göster
)

gridOptions = gb.build()

# AgGrid bileşenini uygulamaya ekleme
grid_response = AgGrid(
    df,
    gridOptions=gridOptions,
    data_return_mode=DataReturnMode.AS_INPUT,
    update_mode=GridUpdateMode.MODEL_CHANGED,
    fit_columns_on_grid_load=True,
    allow_unsafe_jscode=True, 
    enable_enterprise_modules=False,
    height=400, 
    width='100%',
    reload_data=True
)

st.write("---")
st.subheader("Seçilen ve Düzenlenen Veri Çıktısı (AgGrid)")

# Kullanıcının tabloda yaptığı güncellemeyi (sıralama/filtreleme/gruplama) göster
if grid_response['data'] is not None:
    st.dataframe(grid_response['data'])