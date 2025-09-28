import streamlit as st

from converter import convert_to_webp_bytes


st.set_page_config(page_title="Image to WebP Converter", page_icon="🖼️", layout="centered")

st.title("🖼️ Image to WebP Converter")
st.write("Upload any common image (PNG, JPG/JPEG, BMP, TIFF, GIF) and download as WebP. No files are saved to disk.")

uploaded = st.file_uploader(
    "Choose an image file",
    type=["png", "jpg", "jpeg", "bmp", "tif", "tiff", "gif"],
    accept_multiple_files=False,
)

quality = st.slider("Quality (WebP)", min_value=1, max_value=100, value=80)

if uploaded is not None:
    st.image(uploaded, caption="Preview", use_column_width=True)
    try:
        webp_bytes = convert_to_webp_bytes(uploaded, quality=quality)

        # Construct a sensible download filename
        name = uploaded.name.rsplit(".", 1)[0] if "." in uploaded.name else uploaded.name
        download_name = f"{name}.webp"

        st.download_button(
            label="Download WebP",
            data=webp_bytes,
            file_name=download_name,
            mime="image/webp",
            #type="primary",
        )
        st.success("Conversion successful. Click 'Download WebP' to save the file.")
    except ValueError as e:
        st.error(str(e))
    except Exception as e:
        st.error(f"Unexpected error: {e}")
else:
    st.info("Upload an image to begin.")