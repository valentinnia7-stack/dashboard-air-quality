import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# =====================================
# PENGATURAN HALAMAN
# =====================================

st.set_page_config(
    page_title="Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

# =====================================
# DESAIN DASHBOARD
# =====================================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

.main-title {
    color: #17324D;
    font-size: 34px;
    font-weight: 800;
}

.subtitle {
    color: #64748B;
    font-size: 16px;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
}

section[data-testid="stSidebar"] {
    background-color: #17324D;
}

section[data-testid="stSidebar"] * {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# MEMBACA DATASET
# =====================================

df = pd.read_csv("hasil_clustering_air_quality.csv")

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🌍 AIR QUALITY")
st.sidebar.write("Dashboard Analisis Kualitas Udara")
st.sidebar.divider()

st.sidebar.subheader("Filter Cluster")

cluster_list = sorted(df["Cluster"].unique())

selected_cluster = st.sidebar.multiselect(
    "Pilih Cluster",
    options=cluster_list,
    default=cluster_list
)

filtered_df = df[df["Cluster"].isin(selected_cluster)]

# =====================================
# HEADER
# =====================================

st.markdown(
    '<p class="main-title">🌍 Dashboard Analisis Kualitas Udara</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Analisis Pengelompokan Kualitas Udara Menggunakan Algoritma K-Means Clustering</p>',
    unsafe_allow_html=True
)

st.divider()

# =====================================
# INFORMASI DATASET
# =====================================

st.subheader("📊 Ringkasan Dataset")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Jumlah Data", f"{len(filtered_df):,}")

with col2:
    st.metric("Jumlah Kolom", len(df.columns))

with col3:
    st.metric("Jumlah Cluster", filtered_df["Cluster"].nunique())

st.divider()

# =====================================
# GRAFIK JUMLAH CLUSTER
# =====================================

st.subheader("📈 Distribusi Data Setiap Cluster")

cluster_counts = (
    filtered_df["Cluster"]
    .value_counts()
    .sort_index()
)

st.bar_chart(cluster_counts, width="stretch")

# =====================================
# PROFIL CLUSTER
# =====================================

st.divider()
st.subheader("🔍 Rata-rata Parameter Setiap Cluster")

numeric_columns = df.select_dtypes(include="number").columns.tolist()

if "Cluster" in numeric_columns:
    numeric_columns.remove("Cluster")

if numeric_columns:
    selected_parameter = st.selectbox(
        "Pilih parameter kualitas udara",
        numeric_columns
    )

    cluster_profile = (
        filtered_df.groupby("Cluster")[numeric_columns]
        .mean()
    )

    st.bar_chart(
        cluster_profile[[selected_parameter]],
        width="stretch"
    )

# =====================================
# VISUALISASI PCA
# =====================================

st.divider()
st.subheader("🎯 Visualisasi Hasil Clustering dengan PCA")

# Menyiapkan data numerik
data_pca = df[numeric_columns]

# Standardisasi data
scaler = StandardScaler()
data_scaled = scaler.fit_transform(data_pca)

# Mengubah data menjadi 2 dimensi
pca = PCA(n_components=2)
pca_result = pca.fit_transform(data_scaled)

# Membuat dataframe hasil PCA
pca_df = pd.DataFrame(
    pca_result,
    columns=["PCA 1", "PCA 2"]
)

pca_df["Cluster"] = df["Cluster"].values

# Mengikuti filter cluster
pca_df = pca_df[
    pca_df["Cluster"].isin(selected_cluster)
]

# Membuat grafik
fig, ax = plt.subplots(figsize=(10, 6))

for cluster in sorted(pca_df["Cluster"].unique()):
    cluster_data = pca_df[pca_df["Cluster"] == cluster]

    ax.scatter(
        cluster_data["PCA 1"],
        cluster_data["PCA 2"],
        label=f"Cluster {cluster}",
        s=20,
        alpha=0.7
    )

ax.set_title("Visualisasi K-Means Clustering dengan PCA")
ax.set_xlabel("PCA 1")
ax.set_ylabel("PCA 2")
ax.legend()
ax.grid(alpha=0.2)

st.pyplot(fig)
plt.close(fig)

# =====================================
# TABEL DATA
# =====================================

st.divider()
st.subheader("📋 Data Hasil Clustering")

st.dataframe(
    filtered_df,
    width="stretch",
    height=400
)

# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    "<center style='color:#64748B;'>"
    "Air Quality Dashboard | K-Means Clustering"
    "</center>",
    unsafe_allow_html=True
)
