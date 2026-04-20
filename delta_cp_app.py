
import streamlit as st
import numpy as np
from PIL import Image
import matplotlib.cm as cm
import matplotlib.pyplot as plt
from io import BytesIO

st.set_page_config(layout="wide")
st.title("ΔCp Image Difference Tool")

# Upload inputs
col1, col2 = st.columns(2)
with col1:
    img_a_file = st.file_uploader("Upload Image A (baseline)", type=["png", "jpg", "jpeg"])
with col2:
    img_b_file = st.file_uploader("Upload Image B (modified)", type=["png", "jpg", "jpeg"])

# Parameters
st.sidebar.header("Processing Parameters")
clip_min, clip_max = st.sidebar.slider(
    "ΔCp Scale",
    min_value=-1.0,
    max_value=1.0,
    value=(-0.5, 0.5),
    step=0.05
)

if img_a_file and img_b_file:
    img_a = Image.open(img_a_file).convert("RGB")
    img_b = Image.open(img_b_file).convert("RGB")

    if img_a.size != img_b.size:
        st.error("Images must have the same resolution.")
        st.stop()

    A = np.asarray(img_a).astype(np.float32)
    B = np.asarray(img_b).astype(np.float32)

    diff = A - B
    diff_scalar = diff.mean(axis=2)
    diff_norm = diff_scalar / np.max(np.abs(diff_scalar))
    diff_clip = np.clip(diff_norm, clip_min, clip_max)
    diff_scaled = (diff_clip - clip_min) / (clip_max - clip_min)

    cmap = cm.get_cmap("RdBu_r")
    rgb = (cmap(diff_scaled)[..., :3] * 255).astype(np.uint8)
    output_img = Image.fromarray(rgb)

    # Display result
    col_result, col_legend = st.columns([3, 1])
    with col_result:
        st.subheader("Normalized ΔCp Result")
        st.image(output_img, use_container_width=True)

        # Prepare download data
        buf = BytesIO()
        output_img.save(buf, format='PNG')
        download_data = buf.getvalue()

        st.download_button(
            label="Download Image",
            data=download_data,
            file_name="delta_cp.png",
            mime="image/png"
        )

    with col_legend:
        st.subheader("Legend")
        # Create dynamic legend
        fig, ax = plt.subplots(figsize=(1, 4))
        norm = plt.Normalize(vmin=clip_min, vmax=clip_max)
        cb = plt.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=ax, orientation='vertical')
        cb.set_label('ΔCp')
        buf_legend = BytesIO()
        fig.savefig(buf_legend, format='PNG', bbox_inches='tight', dpi=100)
        buf_legend.seek(0)
        plt.close(fig)
        st.image(buf_legend)
