import streamlit as st
from components.navbar import show_navbar

# =================================
# PAGE CONFIGURATION
# =================================

st.set_page_config(
    page_title="Boboiboy Solar",
    layout="wide",
    initial_sidebar_state="expanded"
)
#CSS
def load_css():
    try:
        with open("assets/style.css", "r") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        pass


# =================================
# APPLICATION ENTRY POINT


def main():

    load_css()

    show_navbar()

    st.header("Selamat Datang di Boboiboy Solar")

    st.write(
        """
        **Boboiboy solar** adalah platform perancangan dan simulasi sistem fotovoltaik (PV) surya yang membantu pengguna merencanakan instalasi sistem tenaga surya yang terhubung ke jaringan listrik (on-grid) untuk hunian. 
        
        Web ini menyediakan fitur konfigurasi komponen, penentuan ukuran sistem, estimasi perolehan energi, analisis biaya, serta perhitungan pengembalian investasi untuk mendukung perencanaan energi surya yang tepat dan terinformasi.
        """
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Feature Overview Cards
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 1. Konfigurasi")
            st.caption("Pilih spesifikasi modul PV, inverter, baterai, dan komponen proteksi.")

    with col2:
        with st.container(border=True):
            st.markdown("### 2. Perhitungan")
            st.caption("Validasi rasio kapasitas DC/AC dan dapatkan estimasi total biaya investasi.")

    with col3:
        with st.container(border=True):
            st.markdown("### 3. Simulasi")
            st.caption("Analisis proyeksi energi tahunan, penghematan listrik PLN, dan balik modal.")

    st.markdown("<br>", unsafe_allow_html=True)

    st.info("gaskan merancang panel surya untuk rumah")

    if st.button("Mulai Merancang?", type="primary", use_container_width=True):
        st.switch_page("pages/1_Konfigurasi.py")

# RUN APPLICATION
if __name__ == "__main__":
    main()