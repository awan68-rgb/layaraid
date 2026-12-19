# Layara - Prakiraan Penjualan Tiket Bioskop

Layara adalah proyek data science yang dibuat tim saya akan lawan untuk mengikuti perlombaan **JOINTS UGM 2026** cabang data science.

Proyek ini memprediksi jumlah tiket yang kemungkinan terjual pada **hari ke-4 sampai hari ke-10** setelah sebuah film tayang. Hasil prediksi lalu diubah menjadi rekomendasi yang mudah dipahami, misalnya apakah jumlah layar film perlu dipertahankan, dipantau, atau dikurangi.

## Permasalahan

Di bioskop, jumlah layar untuk sebuah film perlu disesuaikan setiap hari. Jika jumlah layar terlalu banyak padahal penonton berkurang, operasional menjadi kurang efisien. Sebaliknya, jika jumlah layar terlalu sedikit padahal film masih diminati, potensi penjualan tiket bisa hilang.

Layara membantu menjawab pertanyaan berikut:

1. Berapa perkiraan tiket yang terjual pada hari ke-4 sampai hari ke-10?
2. Film apa yang masih sangat diminati?
3. Film mana yang penjualannya mulai melambat?
4. Kapan sebaiknya jumlah layar dipertahankan, dipantau, atau dikurangi?

## Apa yang Dilakukan dalam Eksperimen

### 1. Menyiapkan data

Tim menggunakan data dari kompetisi yang berisi:

- penjualan tiket harian;
- jumlah pertunjukan;
- tingkat okupansi;
- daftar bioskop dan kota;
- profil film;
- harga tiket;
- hari libur;
- data riwayat penjualan pada hari ke-1 sampai hari ke-3.

Hari ke-1 sampai hari ke-3 dianggap sebagai data yang sudah terjadi. Model mempelajari pola dari data tersebut untuk memprediksi hari ke-4 sampai hari ke-10.

### 2. Membuat variabel baru

Tim membuat berbagai variabel pendukung, antara lain:

- total tiket pada tiga hari pertama;
- perubahan penjualan dari hari ke-1 sampai hari ke-3;
- jumlah pertunjukan;
- rata-rata tingkat okupansi;
- perbandingan penjualan film dengan profil bioskop;
- perbandingan penjualan bioskop dengan kota;
- genre dan batas usia film;
- hari dalam minggu;
- hari libur;
- harga tiket;
- hari ke-n sejak film tayang.

Fitur dipisahkan berdasarkan karakteristik film, pasangan film-bioskop, bioskop, kota, kalender, dan harga.

### 3. Mengujikan beberapa pendekatan model

Eksperimen dimulai dengan model dasar, kemudian membandingkannya dengan model yang lebih kompleks.

| Pendekatan | Cara kerja sederhana |
|---|---|
| Baseline skala | Menggunakan rata-rata pola penjualan sebagai perkiraan |
| Model E | Dilatih hanya dari baris yang benar-benar ada penjualan |
| Model Z | Dilatih dengan memperhatikan hari tanpa penjualan |
| Gabungan Z dan E | Menggabungkan prediksi kedua pendekatan |
| Model hurdle | Memisahkan pertanyaan apakah film masih tayang dan berapa tiket yang terjual |

Model yang dipilih adalah **model hurdle berbasis LightGBM**:

1. model klasifikasi memperkirakan peluang film masih tayang pada hari tertentu;
2. model regresi memperkirakan jumlah tiket jika film masih tayang;
3. kedua hasil digabungkan menjadi perkiraan akhir.

Peluang masih tayang dinaikkan dengan pangkat `1,5` untuk menyeimbangkan dampak penjualan dan kemungkinan film berhenti tayang.

### 4. Melakukan validasi

Penilaian menggunakan validasi silang **5 lipatan berdasarkan film**. Dengan cara ini, film yang digunakan untuk menguji model tidak boleh ikut digunakan saat melatih model.

Pengujian dilakukan dengan metrik **MASE**:

`MASE = rata-rata selisih aktual dan perkiraan dibagi skala pasangan film-bioskop`

Semakin kecil nilai MASE, semakin baik hasil prediksi. Hari tanpa penjualan dihitung sebagai nol sesuai aturan evaluasi kompetisi.

## Hasil Eksperimen

Hasil validasi silang menunjukkan urutan performa berikut:

- Model hurdle paling baik;
- lalu model Z;
- gabungan Z dan E;
- model E.

Model hurdle yang dipakai mencapai **MASE validasi silang 0,785**.

Setelan akhir yang dipilih adalah:

- LightGBM learning rate `0,02`;
- `800` iterasi untuk model klasifikasi dan regresi;
- daun regresi `63`;
- minimal `80` baris pada daun regresi;
- `reg_lambda = 1`;
- pangkat peluang masih tayang `1,5`.

Pada pengiriman publik kompetisi, model akhir memperoleh skor **MASE 0,489**. Sebagai perbandingan:

| Model | Skor publik |
|---|---:|
| Model E | 0,739 |
| Gabungan Z dan E | 0,604 |
| Model Z | 0,526 |
| Model hurdle akhir | **0,489** |

Tim juga melakukan percobaan tambahan:

- menguji 53 konfigurasi eksperimen;
- membagi data menjadi latih, validasi, dan uji berdasarkan film;
- menguji model pada lima seed berbeda;
- melakukan validasi silang;
- melakukan uji berbasis waktu;
- menghapus satu kelompok fitur untuk melihat kelompok mana yang paling berpengaruh.

Kelompok fitur yang paling berpengaruh adalah:

1. profil dan riwayat penjualan film;
2. riwayat pasangan film-bioskop;
3. kalender dan harga tiket.

Model mampu mengenali pola **masih tayang atau tidak** dengan cukup baik:

- ROC-AUC `0,858`;
- akurasi `0,821`;
- F1-score `0,869`.

Namun, tim mencatat bahwa penjualan akhir pekan dan beberapa kota yang datanya terbatas masih sulit diprediksi.

> Skor kompetisi menunjukkan performa prediksi, tetapi belum menjadi jaminan bahwa hasil operasional setiap bioskop akan selalu tepat. Prediksi tetap perlu dikombinasikan dengan keputusan dan pengalaman petugas bioskop.

## Hasil yang Dibuat Aplikasi

Aplikasi Layara mengubah angka prediksi menjadi informasi yang mudah dibaca:

- daftar film dari yang diperkirakan paling laku;
- perkiraan tiket per hari;
- informasi film berdasarkan kota atau bioskop;
- status kemungkinan masih tayang;
- rekomendasi:
  - **Pertahankan**: pertahankan jumlah layar;
  - **Pantau**: tunda keputusan dan cek penjualan beberapa hari lagi;
  - **Kurangi**: pertimbangkan mengurangi jumlah layar;
- laporan dalam bentuk Excel, CSV, atau PDF.

Aplikasi juga menyediakan data contoh apabila file kompetisi atau model belum tersedia.

## Cara Kerja Sistem

Alur sistem secara ringkas:

```text
CSV kompetisi
     |
     v
Pembuatan fitur
     |
     v
Model klasifikasi + model regresi LightGBM
     |
     v
Prakiraan tiket hari ke-4 sampai ke-10
     |
     v
Rekomendasi layar dan dashboard Streamlit
```

Modul utama dalam proyek:

- `app.py`: tampilan dan navigasi aplikasi;
- `model_tiket.py`: pemrosesan data dan jalur prediksi model;
- `data_sumber.py`: penghubung antara model dan antarmuka;
- `laporan.py`: pembuatan laporan Excel, CSV, dan PDF;
- `ui.py`: komponen grafik dan tampilan;
- `data_contoh.py`: data cadangan agar aplikasi tetap bisa dijalankan;
- `data/`: file CSV kompetisi dan model `final_model.pkl`;
- `prediksi_penjualan_tiket.ipynb` dan `prediksi_v2.ipynb`: catatan eksperimen.

## Teknologi yang Digunakan

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- LightGBM
- Joblib
- XlsxWriter
- FPDF

## Menjalankan Proyek

### 1. Masuk ke folder proyek

```bash
cd saya_akan_lawan
```

### 2. Buat lingkungan Python

```bash
python -m venv .venv
```

Aktifkan lingkungan:

Windows:

```bash
.venv\Scripts\activate
```

Linux atau macOS:

```bash
source .venv/bin/activate
```

### 3. Instal library

```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi

```bash
streamlit run app.py
```

Lalu buka alamat yang ditampilkan Streamlit, biasanya:

```text
http://localhost:8501
```

## Struktur Folder Data

Pastikan folder `data/` berisi file berikut agar aplikasi memakai prediksi model:

```text
data/
  final_model.pkl
  holidays.csv
  movies.csv
  sample_submission.csv
  test.csv
  test_history.csv
  ticket_prices.csv
  train.csv
```

Jika file tersebut tidak ditemukan, aplikasi akan otomatis memakai data contoh.

## Catatan untuk Penilai dan Pengguna

- Kata **prakiraan** digunakan sebagai pengganti istilah prediksi agar lebih mudah dipahami.
- Aplikasi merupakan alat bantu keputusan, bukan keputusan otomatis mutlak.
- Perubahan mendadak seperti acara besar, cuaca, promosi, atau gangguan bioskop dapat memengaruhi penjualan.
- Angka di dashboard berasal dari model ketika file data dan model tersedia. Jika tidak, dashboard memakai data contoh.
