import os
import pandas as pd
import streamlit as st

def show_product_card(
    name,
    brand,
    description,
    price,
    image,
    quantity_label,
    default_quantity,
    key,
    power_label=None
):
    #Menampilkan kartu produk, input jumlah produk, dan template gambar.
    with st.container(border=True):

        col1, col2 = st.columns([1, 2])

        with col1:
            # Bersihkan nilai image jika NaN atau ada spasi di awal/akhir
            if pd.isna(image) or str(image).strip() == "":
                display_image = ""
            else:
                display_image = str(image).strip().replace("\\", "/")
            uploaded_state_key = f"uploaded_img_{key}"
            if uploaded_state_key in st.session_state:
                display_image = st.session_state[uploaded_state_key]
            elif display_image and not display_image.startswith(("http://", "https://")):
                # Cek berbagai kemungkinan lokasi path relatif
                candidates = [
                    display_image,
                    display_image.removeprefix("pro2/"),
                    os.path.join("pro2", display_image),
                ]
                found = next((p for p in candidates if os.path.exists(p)), None)

                if found:
                    display_image = found
                else:
                    st.caption(f"File tidak ditemukan: `{display_image}`")
                    display_image = "https://placehold.co/500x300?text=Masukkan+Gambar+Disini"

            if not display_image:
                display_image = "https://placehold.co/500x300?text=Masukkan+Gambar+Disini"

            st.image(
                display_image,
                use_container_width=True
            )

        with col2:
            st.markdown(f"### {name}")

            st.caption(description)

            st.write(f"Merek: {brand}")

            if power_label:
                st.write(power_label)

            if price is not None and not pd.isna(price):
                st.markdown(f"**Rp {price:,}**")

            quantity = st.number_input(
                quantity_label,
                min_value=0,
                value=default_quantity,
                step=1,
                key=key
            )
    return quantity or 0