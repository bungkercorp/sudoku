# Game Sudoku ✨

Sebuah game Sudoku klasik yang dibangun menggunakan Python dan pustaka Pygame. Proyek ini menampilkan antarmuka pengguna grafis yang bersih, pembuat teka-teki, dan berbagai kontrol untuk meningkatkan pengalaman bermain.



## Fitur 🚀

* **Pembuatan Teka-Teki Dinamis**: Setiap permainan baru dimulai dengan teka-teki Sudoku unik yang dapat dipecahkan.
* **Pemuatan Teka-Teki Kustom**: Unggah teka-teki dari file teks (`.txt`) untuk memainkan tantangan buatan Anda sendiri.
* **Kontrol Intuitif**: Masukkan angka dengan mudah menggunakan **papan angka** di layar atau **keyboard** Anda.
* **Fungsi Pembantu**: Gunakan tombol **💡 Dapatkan Petunjuk** untuk mengisi sel yang benar, **🔄 Atur Ulang** untuk kembali ke kondisi awal, atau **✨ Solusi** untuk melihat jawaban lengkap.
* **Pengatur Waktu**: Lacak waktu bermain Anda dengan pengatur waktu real-time yang terintegrasi.

---

## Prasyarat 🛠️

Pastikan Anda memiliki **Python** yang terinstal di sistem Anda. Proyek ini juga membutuhkan dua pustaka eksternal: `pygame` dan `tkinter`.

Anda dapat menginstal dependensi ini menggunakan `pip`:

```bash
pip install pygame
```

## Panduan Pengguna 📖
Cara Bermain
Tujuan Sudoku adalah mengisi kotak 9x9 dengan angka 1-9.
Pilih Sel: Klik sel kosong di grid. Sel yang dipilih akan ditandai dengan batas merah.
Masukkan Angka: Gunakan papan angka di sisi kanan atau tombol angka pada keyboard Anda.
Memperbaiki Kesalahan: Pilih sel dan tekan tombol Backspace, Delete, atau 0 untuk menghapus angka.

### Kontrol Game
Number Pad (1-9): Masukkan angka ke sel yang dipilih.
* **📁 Unggah: Muat teka-teki kustom dari file .txt.
* **🔄 Atur Ulang: Kembalikan papan ke kondisi awal teka-teki.
* **✨ Solusi: Secara otomatis mengisi seluruh papan dengan solusi yang benar.
* **🎮 Baru: Mulai permainan baru dengan teka-teki yang berbeda.

Format File Teka-Teki Kustom
Untuk memuat teka-teki Anda sendiri, pastikan file .txt Anda memiliki format grid 9x9. Gunakan angka 0 untuk mewakili sel kosong.

Contoh teka-teki.txt:
