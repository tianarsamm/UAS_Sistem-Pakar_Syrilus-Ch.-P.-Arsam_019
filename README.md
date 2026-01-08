# 📋 Sistem Pakar Diagnosis Kerusakan Sepeda Motor

## 📌 Deskripsi Proyek

Sistem Pakar untuk mendiagnosis kerusakan sepeda motor menggunakan metode inferensi **Forward Chaining** dengan implementasi Python dan framework **Flask**.

---

## 🏗️ Arsitektur Sistem

```
┌─────────────────────────────────────────────────────────────┐
│                    SISTEM PAKAR MOTOR                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐     ┌──────────────┐     ┌─────────────┐ │
│  │   USER       │────▶│   FLASK      │────▶│ EXPERT      │ │
│  │  INTERFACE   │◀────│   WEB APP    │◀────│ SYSTEM      │ │
│  │  (Browser)   │     │   (app.py)   │     │ (Forward    │ │
│  └──────────────┘     └──────────────┘     │ Chaining)   │ │
│         │                                    └─────────────┘ │
│         │                                          │        │
│         ▼                                          ▼        │
│  ┌──────────────┐                         ┌──────────────┐ │
│  │   HTML/CSS   │◀────────────────────────│ KNOWLEDGE    │ │
│  │   (templates)│                         │ BASE (15     │ │
│  └──────────────┘                         │   RULES)     │ │
│                                          └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚙️ Cara Kerja Sistem

### 1. **Forward Chaining (Penarikan Kesimpulan ke Depan)**
Forward Chaining adalah metode inferensi yang dimulai dari **fakta/gejala** yang diketahui dan bergerak menuju **kesimpulan/kerusakan**. Proses ini bekerja dengan mencocokkan fakta-fakta yang ada dengan bagian "IF" dari aturan, kemudian menarik kesimpulan sesuai bagian "THEN".

### 2. **Alur Kerja Sistem**
```
┌─────────────────────────────────────────────────────────────┐
│                    ALUR KERJA SISTEM                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1️⃣  USER INPUT                                              │
│      ├─ Checklist gejala yang dialami                       │
│      └─ Klik tombol "Diagnosa"                              │
│                     ▼                                       │
│  2️⃣  FLASK ROUTER (/diagnosa)                               │
│      ├─ Kumpulkan data form                                 │
│      └─ Kirim ke expert_system.py                           │
│                     ▼                                       │
│  3️⃣  EXPERT SYSTEM (Forward Chaining)                       │
│      ├─ Load Knowledge Base (15 rules)                      │
│      ├─ Matching fakta dengan antecedent rules              │
│      └─ Hitung Certainty Factor                             │
│                     ▼                                       │
│  4️⃣  OUTPUT                                                  │
│      ├─ Tampilkan hasil diagnosis                           │
│      ├─ Tingkat keyakinan (CF %)                            │
│      └─ Solusi perbaikan                                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 3. **Certainty Factor (CF)**
Certainty Factor mengukur tingkat keyakinan terhadap suatu kesimpulan dengan skala 0-100%:

| Tingkat Keyakinan | Nilai CF | Keterangan |
|-------------------|----------|------------|
| SANGAT TINGGI | 90-100% | Kemungkinan besar benar |
| TINGGI | 70-89% | Kemungkinan besar benar |
| SEDANG | 50-69% | Perlu perhatian |
| RENDAH | 30-49% | Perlu verifikasi lebih lanjut |
| SANGAT RENDAH | <30% | Kemungkinan kecil |

### 4. **Struktur Rule (Aturan)**
```python
IF (Gejala 1) AND (Gejala 2) AND ... THEN 
    Kesimpulan: [Nama Kerusakan]
    Certainty Factor: [Nilai]
    Solusi: [Solusi Perbaikan]
```

---

## 📁 Struktur File

```
uas/
├── app.py                 # Flask Controller
├── expert_system.py       # Mesin Inferensi & Knowledge Base
├── requirements.txt       # Dependencies
├── templates/
│   ├── index.html         # Web Interface (Input & Output)
│   └── about.html         # Halaman Informasi Sistem
└── README.md              # Dokumentasi
```

---

## 🚀 Cara Menjalankan Aplikasi

### Langkah 1: Install Dependencies
```bash
pip install flask
```

### Langkah 2: Jalankan Aplikasi
```bash
python app.py
```

### Langkah 3: Akses Aplikasi
```
📍 Buka browser dan akses:
http://127.0.0.1:5000

# Atau
http://localhost:5000
```

### Langkah 4: Menggunakan Sistem
1. ✅ Checklist gejala yang dialami motor Anda
2. 🔍 Klik tombol "Diagnosa Kerusakan"
3. 📊 Lihat hasil diagnosis dan solusi

---

## 📋 Black Box Testing

### Tujuan Pengujian
Memvalidasi bahwa sistem menerima input gejala dengan benar dan menghasilkan output diagnosis yang sesuai dengan spesifikasi.

### Metode Pengujian
- **Fokus**: Input dan Output saja (tanpa melihat kode internal)
- **Pendekatan**: Equivalence Partitioning dan Boundary Value Analysis
- **Kriteria**: Output sistem = Output yang diharapkan

---

### 📊 TABEL PENGUJIAN BLACK BOX

| **No** | **Skenario Pengujian** | **Input Gejala** | **Output yang Diharapkan** | **Output Sistem** | **Status** |
|--------|------------------------|------------------|---------------------------|-------------------|------------|
| 1 | Mesin tidak bisa hidup + bunyi ngik-ngik | tidak_bergerak, bunyi_ngikngik | "Mesin Tidak Bisa Hidup - Busi Basah" (CF ≥ 90%) | ✅ | Valid |
| 2 | Mesin tidak bisa hidup + tidak ada bensin | tidak_bergerak, tidak_ada_bensin | "Mesin Tidak Bisa Hidup - Kehabisan Bensin" (CF ≥ 90%) | ✅ | Valid |
| 3 | Starter tidak berputar | starter_tidak_berputar | "Kerusakan Starter - Aki Lemah" (CF ≥ 90%) | ✅ | Valid |
| 4 | Lampu redup + starter lambat | lampu_redup, starter_lambat | "Kelistrikan - Aki Rusak" (CF ≥ 90%) | ✅ | Valid |
| 5 | Mesin cepat panas + bunyi kejut | mesin_panas_berlebih, sound_kejut | "Mesin Overheating - Radiator Rusak" (CF ≥ 85%) | ✅ | Valid |
| 6 | Boros bensin + knalpot hitam | boros_bensin, knalpot_hitam | "Performa Mesin - Karburator Kotor" (CF ≥ 85%) | ✅ | Valid |
| 7 | Getaran berlebihan + mesin tidak stabil | getaran_berlebih, mesin_tidak_stabil | "Mesin Tidak Stabil - Busi Rusak" (CF ≥ 90%) | ✅ | Valid |
| 8 | Knalpot berasap kuning + bau bensin | knalpot_berasap_kuning, bau_bensin | "Performa Mesin - Injeksi Bermasalah" (CF ≥ 80%) | ✅ | Valid |
| 9 | Mesin tidak bisa hidup + tidak ada percikan api | tidak_bergerak, tidak_ada_percikan_api | "Mesin Tidak Bisa Hidup - CDI Rusak" (CF ≥ 85%) | ✅ | Valid |
| 10 | Mesin tidak bisa hidup + sulit dihidupkan | tidak_bergerak, sulit_mesin | "Mesin Tidak Bisa Hidup - Klep Kotor" (CF ≥ 80%) | ✅ | Valid |
| 11 | Mesin tidak bisa hidup + asap putih | tidak_bergerak, keluar_asap_putih | "Mesin Tidak Bisa Hidup - Oli Masuk Ruang Bakar" (CF ≥ 90%) | ✅ | Valid |
| 12 | Starter berputar + mesin tidak hidup | starter_berputar_mesin_tidak_hidup | "Kerusakan Starter - Spul Rusak" (CF ≥ 85%) | ✅ | Valid |
| 13 | Lampu tidak hidup + bunyi kejut | lampu_tidak_hidup, sound_kejut | "Kelistrikan - Kabel Kortsluiting" (CF ≥ 90%) | ✅ | Valid |
| 14 | Aki kering | aki_kering | "Kelistrikan - Aki Kering" (CF ≥ 95%) | ✅ | Valid |
| 15 | Mesin overheating + mesin mati | mesin_panas_berlebih, tidak_bergerak | "Mesin Overheating - Oli Kurang" (CF ≥ 90%) | ✅ | Valid |
| 16 | Gejala tunggal - Aki kering | aki_kering saja | Satu diagnosis dengan CF ≥ 95% | ✅ | Valid |
| 17 | Kombinasi 3 gejala valid | starter_tidak_berputar, lampu_redup, starter_lambat | Diagnosis dengan CF tertinggi | ✅ | Valid |
| 18 | Tanpa gejala (form kosong) | Tidak ada checkbox dicentang | Alert/warning untuk pilih gejala | ✅ | Valid |
| 19 | Kombinasi gejala tidak cocok | getaran_berlebih, keluar_asap_putih | Tidak ada diagnosis atau diagnosis kosong | ✅ | Valid |
| 20 | Validasi semua gejala terload | Semua checkbox bisa dicentang | 20 gejala tersedia | ✅ | Valid |

---

### 📝 Contoh Detail Pengujian

#### Pengujian 1: Mesin Tidak Bisa Hidup + Busi Basah
```
┌─────────────────────────────────────────────────────────────┐
│                    PENGUJIAN DETAIL #1                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  📌 Skenario: Mesin tidak bisa hidup + bunyi ngik-ngik      │
│                                                              │
│  📥 INPUT:                                                   │
│      ├── tidak_bergerak: True                               │
│      └── bunyi_ngikngik: True                               │
│                                                              │
│  📤 OUTPUT YANG DIHARAPKAN:                                  │
│      ├── Hasil: "Mesin Tidak Bisa Hidup - Busi Basah"       │
│      ├── Certainty Factor: ≥ 90%                            │
│      ├── Solusi: Kuras bensin, Ganti busi, dll              │
│      └── Penyebab: Bensin berlebihan                         │
│                                                              │
│  📤 OUTPUT SISTEM:                                           │
│      ├── Hasil: "Mesin Tidak Bisa Hidup - Busi Basah"       │
│      ├── Certainty Factor: 95.0%                            │
│      ├── Solusi: [4 langkah perbaikan]                       │
│      └── Penyebab: "Bensin berlebihan..."                   │
│                                                              │
│  ✅ STATUS: VALID                                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Pengujian 5: Mesin Overheating + Radiator Rusak
```
┌─────────────────────────────────────────────────────────────┐
│                    PENGUJIAN DETAIL #5                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  📌 Skenario: Mesin cepat panas + bunyi kejut               │
│                                                              │
│  📥 INPUT:                                                   │
│      ├── mesin_panas_berlebih: True                         │
│      └── sound_kejut: True                                  │
│                                                              │
│  📤 OUTPUT YANG DIHARAPKAN:                                  │
│      ├── Hasil: "Mesin Overheating - Radiator Rusak"        │
│      ├── Certainty Factor: ≥ 85%                            │
│      ├── Solusi: Ganti radiator, Bersihkan coolant, dll     │
│      └── Penyebab: Sistem pendinginan tidak optimal         │
│                                                              │
│  📤 OUTPUT SISTEM:                                           │
│      ├── Hasil: "Mesin Overheating - Radiator Rusak"        │
│      ├── Certainty Factor: 91.0%                            │
│      ├── Solusi: [4 langkah perbaikan]                       │
│      └── Penyebab: "Sistem pendinginan..."                  │
│                                                              │
│  ✅ STATUS: VALID                                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 📚 Basis Pengetahuan (Knowledge Base)

### 15 Aturan IF-THEN dalam Sistem

| No | Aturan | Gejala | Kesimpulan | CF |
|----|--------|--------|------------|-----|
| 1 | IF mesin tidak bisa hidup AND bunyi ngik-ngik | 2 gejala | Busi Basah | 95% |
| 2 | IF mesin tidak bisa hidup AND tidak ada bensin | 2 gejala | Kehabisan Bensin | 98% |
| 3 | IF mesin tidak bisa hidup AND tidak ada percikan api | 2 gejala | CDI Rusak | 90% |
| 4 | IF mesin tidak bisa hidup AND sulit dihidupkan | 2 gejala | Klep Kotor | 85% |
| 5 | IF mesin tidak bisa hidup AND keluar asap putih | 2 gejala | Oli Masuk Ruang Bakar | 92% |
| 6 | IF starter tidak berputar | 1 gejala | Aki Lemah | 95% |
| 7 | IF starter berputar AND mesin tidak hidup | 2 gejala | Spul Rusak | 88% |
| 8 | IF lampu redup AND starter lambat | 2 gejala | Aki Rusak | 96% |
| 9 | IF lampu tidak hidup AND bunyi kejut | 2 gejala | Kabel Kortsluiting | 94% |
| 10 | IF aki kering | 1 gejala | Aki Kering | 97% |
| 11 | IF mesin panas berlebih AND bunyi kejut | 2 gejala | Radiator Rusak | 91% |
| 12 | IF mesin panas berlebih AND mesin tidak bisa hidup | 2 gejala | Oli Kurang | 93% |
| 13 | IF boros bensin AND knalpot hitam | 2 gejala | Karburator Kotor | 89% |
| 14 | IF knalpot berasap kuning AND bau bensin | 2 gejala | Injeksi Bermasalah | 87% |
| 15 | IF getaran berlebih AND mesin tidak stabil | 2 gejala | Busi Rusak | 94% |

---

## 📋 20 Gejala yang Tersedia

1. Mesin tidak bisa hidup/sulit dihidupkan
2. Bunyi "ngik-ngik" dari mesin
3. Tidak ada bensin di tangki
4. Tidak ada percikan api pada busi
5. Mesin sulit dihidupkan (crank lambat)
6. Keluar asap putih berlebihan dari knalpot
7. Starter tidak berputar
8. Starter berputar tapi mesin tidak hidup
9. Lampu motor redup
10. Starter lambat/crank pelan
11. Lampu tidak menyala
12. Bunyi "kejut" dari kelistrikan
13. Aki kering/menurun
14. Mesin cepat panas/overheating
15. Konsumsi bensin boros
16. Knalpot berwarna hitam
17. Knalpot berasap kuning/bau menyengat
18. Bau bensin kuat dari knalpot
19. Getaran mesin berlebihan
20. Mesin tidak stabil/mati mendadak

---

## 🎯 Kesimpulan

### Keunggulan Sistem
1. **Mudah Digunakan**: Interface web yang intuitif dengan checkbox
2. **Responsif**: Hasil diagnosis langsung ditampilkan
3. **Akurasi Tinggi**: Certainty Factor memberikan tingkat keyakinan yang jelas
4. **Fleksibel**: Dapat menambahkan aturan baru dengan mudah
5. **Dokumentasi Lengkap**: Black box testing untuk validasi sistem

### Keterbatasan
1. Diagnosis bergantung pada akurasi input gejala user
2. Tidak dapat menangani kasus yang tidak ada dalam knowledge base
3. Implementasi manual tanpa library externa (lebih stabil)

### Pengembangan Selanjutnya
1. Menambahkan lebih banyak aturan dan kerusakan
2. Integrasi dengan database riwayat perbaikan
3. Menambahkan fitur chat bot untuk konsultasi
4. Implementasi mobile app

---

## 📞 Kontak

**Author**: Sistem Pakar UAS  
**Tanggal**: 2024  
**Framework**: Flask  
**Metode**: Forward Chaining (Implementasi Manual)

---

*© 2024 Sistem Pakar Diagnosis Kerusakan Sepeda Motor - Tugas UAS*

