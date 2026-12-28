# Analisis Pengelompokan Kualitas Udara Menggunakan K-Means Clustering

## 1. Tentang Proyek

Proyek ini merupakan penerapan salah satu metode data mining untuk mengelompokkan data kualitas udara menggunakan algoritma **K-Means Clustering**.

Tujuan dari proyek ini adalah mengetahui bagaimana data kualitas udara dapat dikelompokkan berdasarkan kemiripan nilai dari beberapa parameter polusi dan hasil pengukuran sensor. Dengan adanya pengelompokan tersebut, data yang awalnya berbentuk angka dapat dibagi menjadi beberapa kelompok sehingga lebih mudah untuk dianalisis.

Selain melakukan pengolahan data, proyek ini juga dilengkapi dengan dashboard interaktif yang dibuat menggunakan Streamlit. Dashboard tersebut digunakan untuk menampilkan hasil pengelompokan dalam bentuk grafik, visualisasi PCA, dan tabel data.

## 2. Tujuan Proyek

Beberapa tujuan dari pengerjaan proyek ini adalah:

1. Memahami proses pengolahan dan pembersihan dataset kualitas udara.
2. Menerapkan algoritma K-Means Clustering untuk mengelompokkan data.
3. Menentukan jumlah kelompok menggunakan metode Elbow.
4. Melihat persebaran data hasil clustering menggunakan visualisasi PCA.
5. Menampilkan hasil analisis dalam bentuk dashboard yang mudah dipahami.

## 3. Dataset yang Digunakan

Dataset yang digunakan dalam proyek ini adalah **Air Quality UCI Dataset** yang diperoleh dari Kaggle.

Dataset ini berisi hasil pengukuran kualitas udara dengan beberapa parameter, seperti:

- CO(GT): pengukuran karbon monoksida.
- PT08.S1(CO): hasil pengukuran sensor untuk karbon monoksida.
- NMHC(GT): pengukuran hidrokarbon non-metana.
- C6H6(GT): pengukuran benzena.
- NOx(GT): pengukuran nitrogen oksida.
- NO2(GT): pengukuran nitrogen dioksida.
- T: suhu udara.
- RH: kelembapan relatif.
- AH: kelembapan absolut.

Selain parameter tersebut, dataset juga memiliki informasi tanggal dan waktu pengukuran.

**Sumber dataset:**

https://www.kaggle.com/datasets/dakshbhalala/uci-air-quality-dataset

## 4. Tools dan Teknologi

Beberapa tools dan teknologi yang digunakan dalam proyek ini adalah:

| Tools | Kegunaan |
|---|---|
| Python | Bahasa pemrograman yang digunakan. |
| Google Colab | Tempat melakukan pengolahan dan analisis data. |
| Pandas | Membaca, mengolah, dan membersihkan dataset. |
| NumPy | Membantu pengolahan data numerik. |
| Scikit-learn | Menjalankan algoritma K-Means, standardisasi, dan PCA. |
| Matplotlib | Membuat grafik dan visualisasi data. |
| Visual Studio Code | Tempat membuat program dashboard. |
| Streamlit | Membuat dashboard agar hasil analisis dapat ditampilkan secara online. |
| GitHub | Menyimpan dan membagikan file serta kode proyek. |

## 5. Tahapan Pengerjaan

Pengolahan data dilakukan menggunakan Google Colab. Berikut tahapan yang dikerjakan:

### 5.1 Membaca Dataset

Dataset dimasukkan ke Google Colab dan dibaca menggunakan library Pandas. Tahap ini dilakukan untuk melihat isi awal dataset sebelum dilakukan pengolahan.

### 5.2 Memeriksa Data

Memeriksa jumlah baris, jumlah kolom, nama kolom, tipe data, serta kondisi data untuk mengetahui apakah terdapat nilai yang kosong atau tidak sesuai.

### 5.3 Membersihkan Data

Pembersihan data dilakukan melalui beberapa proses:

- Menghapus kolom Unnamed yang tidak diperlukan.
- Mengganti nilai -200 menjadi NaN karena nilai tersebut menunjukkan pengukuran yang tidak tersedia.
- Menghapus baris yang masih memiliki nilai kosong.

### 5.4 Memilih Data Numerik

Setelah data dibersihkan, kolom yang memiliki tipe data numerik dipilih untuk digunakan dalam proses clustering.

### 5.5 Standardisasi Data

Data distandardisasi menggunakan StandardScaler. Proses ini bertujuan menyamakan skala nilai setiap parameter agar perbedaan satuan tidak terlalu memengaruhi proses pengelompokan.

### 5.6 Menentukan Jumlah Cluster dengan Metode Elbow

Metode Elbow digunakan untuk membantu menentukan jumlah cluster yang sesuai.

Pada tahap ini, dilakukan pengujian beberapa jumlah cluster, kemudian hasilnya ditampilkan dalam bentuk grafik. Berdasarkan grafik Elbow yang diperoleh dari praktikum, jumlah cluster yang dipilih adalah 3.

### 5.7 Proses K-Means Clustering

Setelah menentukan jumlah cluster, algoritma K-Means diterapkan dengan menggunakan 3 kelompok.

Hasil dari proses ini memberikan label cluster pada setiap data, yaitu:

- Cluster 0
- Cluster 1
- Cluster 2

Setiap data masuk ke dalam kelompok berdasarkan kemiripan nilai parameter yang digunakan.

### 5.8 Melihat Rata-rata Setiap Cluster

Rata-rata nilai parameter pada setiap cluster dihitung untuk membantu melihat karakteristik masing-masing kelompok.

### 5.9 Visualisasi PCA

PCA (Principal Component Analysis) digunakan untuk menampilkan hasil clustering dalam bentuk dua dimensi.

Visualisasi ini membantu melihat persebaran data dan perbedaan kelompok melalui titik-titik pada grafik. Setiap warna menunjukkan cluster yang berbeda.

### 5.10 Menghitung Silhouette Score

Silhouette Score digunakan sebagai salah satu cara untuk melihat kualitas hasil pengelompokan. Nilai ini membantu mengetahui seberapa dekat suatu data dengan kelompoknya dibandingkan dengan kelompok lain.

### 5.11 Menyimpan Hasil Clustering

Setelah proses clustering selesai, hasilnya disimpan dalam file CSV dengan nama `hasil_clustering_air_quality.csv`. File tersebut kemudian digunakan sebagai sumber data untuk dashboard.

## 6. Hasil Pengolahan Data

Setelah melalui proses pembersihan data, diperoleh **827 baris data** yang digunakan dalam dashboard.

Berdasarkan metode Elbow, jumlah cluster yang digunakan dalam proses K-Means adalah 3 kelompok.

Hasil clustering ditampilkan dalam beberapa bentuk, yaitu:

1. Diagram batang untuk melihat jumlah data pada setiap cluster.
2. Perhitungan rata-rata parameter untuk melihat nilai setiap kelompok.
3. Visualisasi PCA untuk melihat persebaran data berdasarkan hasil clustering.
4. Tabel yang berisi data beserta label cluster masing-masing.

Hasil pengelompokan ini menunjukkan bahwa algoritma K-Means dapat digunakan untuk membagi data kualitas udara berdasarkan kemiripan nilai parameternya.

## 7. Pembuatan Dashboard

Setelah pengolahan data selesai di Google Colab, tahap berikutnya adalah membuat dashboard menggunakan Streamlit melalui Visual Studio Code.

Dashboard dibuat agar hasil clustering dapat dilihat dengan lebih mudah tanpa harus membuka notebook Google Colab.

Beberapa bagian yang tersedia pada dashboard adalah:

- **Ringkasan Dataset:** menampilkan jumlah data, jumlah kolom, dan jumlah cluster.
- **Distribusi Data Setiap Cluster:** menampilkan jumlah data yang masuk ke setiap kelompok.
- **Rata-rata Parameter Setiap Cluster:** menampilkan rata-rata nilai parameter berdasarkan cluster yang dipilih.
- **Visualisasi PCA:** menampilkan persebaran data dalam bentuk titik-titik berdasarkan kelompoknya.
- **Data Hasil Clustering:** menampilkan tabel data yang sudah memiliki label cluster.
- **Filter Cluster:** memungkinkan pengguna memilih cluster yang ingin ditampilkan.

## 8. Publikasi Proyek

Proyek ini dipublikasikan menggunakan GitHub dan Streamlit Community Cloud.

GitHub digunakan untuk menyimpan file program dan dataset, sedangkan Streamlit Community Cloud digunakan untuk menjalankan dashboard agar dapat diakses secara online.

**Link Dashboard:**

https://dashboard-air-quality-nia.streamlit.app

**Link Repository GitHub:**

https://github.com/valentinnia7-stack/dashboard-air-quality

## 9. Cara Menjalankan Program

Jika ingin menjalankan dashboard melalui komputer sendiri, ikuti langkah berikut:

1. Pastikan Python sudah terpasang.
2. Unduh atau clone repository GitHub proyek ini.
3. Buka folder proyek melalui Visual Studio Code.
4. Buka terminal pada folder proyek.
5. Instal library yang dibutuhkan dengan perintah:

`py -m pip install -r requirements.txt`

6. Jalankan dashboard menggunakan perintah:

`py -m streamlit run app.py`

7. Buka alamat lokal yang muncul pada terminal untuk melihat dashboard.

## 10. Kesimpulan

Berdasarkan proyek yang telah dikerjakan, dataset kualitas udara berhasil diolah menggunakan algoritma K-Means Clustering. Sebelum proses pengelompokan dilakukan, data terlebih dahulu dibersihkan dan distandardisasi agar dapat digunakan dalam proses analisis.

Melalui metode Elbow, dipilih 3 cluster untuk mengelompokkan data berdasarkan kemiripan nilai parameternya. Hasil pengelompokan kemudian ditampilkan menggunakan diagram batang dan visualisasi PCA agar persebaran data lebih mudah dilihat.

Selain itu, hasil analisis berhasil ditampilkan dalam dashboard berbasis Streamlit dan dipublikasikan secara online. Dengan demikian, proyek ini memberikan pengalaman dalam melakukan pengolahan data, menerapkan algoritma clustering, membuat visualisasi, hingga memublikasikan hasil analisis dalam bentuk dashboard.

---

**Proyek ini dibuat sebagai bagian dari tugas perkuliahan untuk mempelajari penerapan data mining, khususnya algoritma K-Means Clustering, dalam pengelompokan data kualitas udara.**
