import streamlit as st
import xarray as xr
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.preprocessing import StandardScaler

# ================= Fungsi bantu =================
def pick_coord_names(ds):
    """Cari nama koordinat latitude dan longitude dari dataset NetCDF"""
    lat_candidates = ["lat", "latitude", "Latitude", "LAT", "y"]
    lon_candidates = ["lon", "longitude", "Longitude", "LON", "x"]

    lat_name = None
    lon_name = None

    for name in ds.coords:
        if name in lat_candidates:
            lat_name = name
        if name in lon_candidates:
            lon_name = name

    if lat_name is None or lon_name is None:
        raise ValueError("Latitude/Longitude variable not ditemukan di dataset!")

    return lat_name, lon_name
# =================================================

st.title("🌧️ Analisis Curah Hujan dengan SOM (Self-Organizing Map)")

uploaded_file = st.file_uploader("Upload file NetCDF (.nc)", type=["nc"])

if uploaded_file is not None:
    try:
        # Buka dataset
        ds_tmp = xr.open_dataset(uploaded_file, engine="netcdf4")

        # Cari nama koordinat
        lat_name, lon_name = pick_coord_names(ds_tmp)

        st.success(f"✅ Ditemukan koordinat: lat = {lat_name}, lon = {lon_name}")

        # Ambil data variabel pertama selain koordinat
        var_candidates = [v for v in ds_tmp.data_vars]
        if var_candidates:
            var_name = var_candidates[0]
            st.info(f"📊 Variabel yang dipakai: {var_name}")

            # Ubah jadi DataFrame untuk ditampilkan
            df = ds_tmp[var_name].to_dataframe().reset_index()
            st.write(df.head())

            # Visualisasi sederhana
            fig = px.scatter(df, x=lon_name, y=lat_name, color=var_name,
                             title="Sebaran Data dari NetCDF")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Tidak ada variabel data dalam file ini.")

    except Exception as e:
        st.error(f"Gagal membaca file: {e}")
