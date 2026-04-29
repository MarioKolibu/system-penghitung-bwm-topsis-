# Perhitungan-BWM-TOPSIS-dalam-menentukan-tim-basket-NBA-Terbaik
# 📊 Sistem Pendukung Keputusan Penentuan Tim Basket Terbaik  
### Metode BWM-TOPSIS

## 📌 Deskripsi
Sistem ini merupakan aplikasi berbasis Python (Streamlit) yang digunakan untuk membantu pengambilan keputusan dalam menentukan tim basket terbaik menggunakan kombinasi metode **Best Worst Method (BWM)** dan **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)**.

Metode BWM digunakan untuk menentukan bobot kriteria secara optimal, sedangkan metode TOPSIS digunakan untuk melakukan perangkingan alternatif berdasarkan kedekatan dengan solusi ideal positif dan negatif.

---

## 🎯 Tujuan
- Membantu pengguna dalam menentukan tim basket terbaik secara objektif  
- Mengurangi subjektivitas dalam pengambilan keputusan  
- Menghasilkan peringkat alternatif berdasarkan perhitungan matematis  

---

## ⚙️ Metode yang Digunakan

### 1. Best Worst Method (BWM)
Digunakan untuk menentukan bobot kriteria dengan langkah:
- Menentukan kriteria terbaik (Best) dan terburuk (Worst)  
- Membuat perbandingan antar kriteria  
- Menghitung bobot optimal  

### 2. TOPSIS
Digunakan untuk perangkingan alternatif:
1. Normalisasi matriks keputusan  
2. Pembobotan matriks  
3. Menentukan solusi ideal positif (D+) dan negatif (D-)  
4. Menghitung jarak ke solusi ideal  
5. Menghitung nilai preferensi  
6. Menentukan ranking  

---

## 🧩 Fitur Sistem
- Input data kriteria  
- Input data alternatif (tim basket)  
- Input nilai setiap alternatif terhadap kriteria  
- Perhitungan bobot menggunakan BWM  
- Proses TOPSIS secara otomatis  
- Menampilkan hasil ranking tim terbaik  
- Antarmuka interaktif berbasis Streamlit  

---

## 🗂️ Struktur Project