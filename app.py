import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Alumina Heat Transfer Calculator", layout="wide")

st.title("🔥 Alumina Heat Transfer Calculator")
st.markdown("Pengiraan kadar pemindahan haba menggunakan **Hukum Fourier** ($\\dot{Q} = \\frac{k \\cdot A \\cdot \\Delta T}{L}$).")

# Sidebar untuk input parameter
st.sidebar.header("1. Sifat Bahan (Thermal Conductivity)")

preset = st.sidebar.checkbox("Guna nilai rujukan Alumina (25°C)", value=True)
if preset:
    k_porous = st.sidebar.number_input("Porous Alumina, k (W/m·K)", min_value=0.01, value=2.5, step=0.1)
    k_dense = st.sidebar.number_input("Dense Alumina, k (W/m·K)", min_value=0.01, value=30.0, step=0.5)
else:
    k_porous = st.sidebar.number_input("Porous Alumina, k (W/m·K)", min_value=0.01, value=1.0, step=0.1)
    k_dense = st.sidebar.number_input("Dense Alumina, k (W/m·K)", min_value=0.01, value=25.0, step=0.5)

st.sidebar.header("2. Keadaan Operasi")
area = st.sidebar.number_input("Luas keratan rentas, A (m²)", min_value=0.0001, value=0.05, format="%.4f")
thickness = st.sidebar.number_input("Ketebalan bahan, L (m)", min_value=0.001, value=0.02, format="%.3f")
hot_temp = st.sidebar.number_input("Suhu bahagian panas, T_hot (°C)", value=500.0, step=10.0)
cold_temp = st.sidebar.number_input("Suhu bahagian sejuk, T_cold (°C)", value=30.0, step=5.0)

# Semakan input
if hot_temp <= cold_temp:
    st.error("⚠️ Suhu bahagian panas ($T_{hot}$) mestilah lebih tinggi daripada suhu bahagian sejuk ($T_{cold}$).")
else:
    # Pengiraan Hukum Fourier
    delta_T = hot_temp - cold_temp
    Q_porous = (k_porous * area * delta_T) / thickness
    Q_dense = (k_dense * area * delta_T) / thickness

    # Paparan metrik keputusan
    st.subheader("Keputusan Pengiraan")
    col1, col2, col3 = st.columns(3)
    col1.metric("Perbezaan Suhu (ΔT)", f"{delta_T:.2f} °C")
    col2.metric("Porous Alumina (Q)", f"{Q_porous:.2f} W")
    col3.metric("Dense Alumina (Q)", f"{Q_dense:.2f} W")

    if Q_porous < Q_dense:
        st.info(f"**Porous alumina** mempunyai kadar pemindahan haba lebih rendah ({Q_porous:.2f} W berbanding {Q_dense:.2f} W) — lebih sesuai sebagai penebat haba.")
    elif Q_dense < Q_porous:
        st.info(f"**Dense alumina** mempunyai kadar pemindahan haba lebih rendah ({Q_dense:.2f} W berbanding {Q_porous:.2f} W).")
    else:
        st.info("Kedua-dua bahan mempunyai kadar pemindahan haba yang sama.")

    st.divider()

    # Paparan dua graf bersebelahan
    st.subheader("Visualisasi Perbandingan")
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        fig1, ax1 = plt.subplots(figsize=(6, 4.5))
        materials = ["Porous Alumina", "Dense Alumina"]
        heat_rates = [Q_porous, Q_dense]
        bars = ax1.bar(materials, heat_rates, color=["#4C78A8", "#F58518"])
        ax1.set_title("Perbandingan Kadar Pemindahan Haba")
        ax1.set_xlabel("Jenis Bahan Alumina")
        ax1.set_ylabel("Kadar Pemindahan Haba (W)")
        ax1.bar_label(bars, fmt="%.1f W", padding=3)
        ax1.set_ylim(0, max(heat_rates) * 1.15)
        plt.tight_layout()
        st.pyplot(fig1)

    with chart_col2:
        thickness_values = np.linspace(0.01, 0.10, 50)
        porous_results = (k_porous * area * delta_T) / thickness_values
        dense_results = (k_dense * area * delta_T) / thickness_values

        fig2, ax2 = plt.subplots(figsize=(6, 4.5))
        ax2.plot(thickness_values, porous_results, label="Porous Alumina", color="#4C78A8", linewidth=2)
        ax2.plot(thickness_values, dense_results, label="Dense Alumina", color="#F58518", linewidth=2)
        ax2.axvline(thickness, color="gray", linestyle="--", alpha=0.7, label=f"Ketebalan semasa ({thickness} m)")
        ax2.set_title("Kesan Ketebalan terhadap Pemindahan Haba")
        ax2.set_xlabel("Ketebalan Bahan (m)")
        ax2.set_ylabel("Kadar Pemindahan Haba (W)")
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig2)