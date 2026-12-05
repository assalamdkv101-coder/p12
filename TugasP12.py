
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Pengeluaran Bulanan",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Dashboard Pengeluaran Bulanan")
st.write("Dashboard untuk memantau pengeluaran setiap bulan.")

st.divider()


df = pd.read_csv("databulanan.csv")

df["Tanggal"] = pd.to_datetime(df["Tanggal"])


st.sidebar.header("Filter Data")

daftar_bulan = sorted(
    df["Tanggal"].dt.strftime("%Y-%m").unique()
)

bulan = st.sidebar.selectbox(
    "Pilih Bulan",
    ["Semua Bulan"] + daftar_bulan
)

daftar_kategori = sorted(df["Kategori"].unique())

kategori = st.sidebar.multiselect(
    "Pilih Kategori",
    daftar_kategori,
    default=daftar_kategori
)


data = df.copy()

if bulan != "Semua Bulan":
    data = data[
        data["Tanggal"].dt.strftime("%Y-%m") == bulan
    ]

data = data[data["Kategori"].isin(kategori)]


total = data["Jumlah"].sum()

rata_rata = data["Jumlah"].mean() if not data.empty else 0

kolom1, kolom2 = st.columns(2)

kolom1.metric(
    "Total Pengeluaran",
    f"Rp {total:,.0f}"
)

kolom2.metric(
    "Rata-rata Pengeluaran",
    f"Rp {rata_rata:,.0f}"
)

st.divider()


st.subheader("📊 Grafik Pengeluaran Bulanan")

if not data.empty:

    grafik = data.copy()

    grafik["Bulan"] = grafik["Tanggal"].dt.strftime("%Y-%m")

    grafik = grafik.groupby("Bulan")["Jumlah"].sum()

    st.bar_chart(grafik)

else:
    st.warning("Tidak ada data untuk ditampilkan.")


st.subheader("📋 Tabel Data Pengeluaran")

st.dataframe(
    data,
    use_container_width=True
)


csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Data CSV",
    data=csv,
    file_name="pengeluaran_bulanan.csv",
    mime="text/csv"
)


st.divider()

st.caption(
    "Dashboard Pengeluaran Bulanan | Streamlit & Pandas"
)
