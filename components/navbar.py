import streamlit as st
def show_navbar():
    col1, col2 = st.columns([2, 3])
    with col1:
        st.markdown(
            """
            <div class="navbar-brand">
                Boboiboy Solar
            </div>
            """,
            unsafe_allow_html=True
        )
    with col2:
        st.markdown(
            """
            <div class="navbar-subtitle">
                Hitung biaya dan produksi anda sendiri 
            </div>
            """,
            unsafe_allow_html=True
        )
    st.divider()