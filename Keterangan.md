# Penjelasan Kode Sudoku (Baris per Baris)
Berikut adalah penjelasan rinci untuk setiap bagian dari kode game Sudoku, diatur berdasarkan fungsinya agar lebih mudah dipahami.

## 1. Inisialisasi dan Konstanta
Bagian ini menyiapkan lingkungan Pygame dan mendefinisikan variabel-variabel dasar yang digunakan di seluruh program.
```bash
import pygame
import random
import copy
import time
import tkinter as tk
from tkinter import filedialog

# Initialize Pygame
pygame.init()

# Constants for dimensions and colors
WIDTH, HEIGHT = 800, 650
GRID_SIZE = 450
CELL_SIZE = GRID_SIZE // 9
MARGIN = 30

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
# ... dan warna lainnya

# Create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Game")

# Font setup
title_font = pygame.font.SysFont('Arial', 16)
button_font = pygame.font.SysFont('Arial', 20, bold=True)
number_font = pygame.font.SysFont('Arial', 28)
timer_font = pygame.font.SysFont('Arial', 14)
```

* import: Mengimpor pustaka yang diperlukan: pygame untuk grafis, random untuk pembuatan teka-teki, copy untuk duplikasi objek, time untuk pengatur waktu, dan tkinter untuk membuka dialog file.
* pygame.init(): Harus dipanggil sebelum menggunakan modul Pygame lainnya untuk menginisialisasi pustaka.
* Konstanta: Mendefinisikan ukuran jendela (WIDTH, HEIGHT), ukuran grid (GRID_SIZE), dan ukuran sel (CELL_SIZE). MARGIN memberikan ruang di sekitar grid.
* Warna: Mendefinisikan warna dalam format RGB untuk digunakan di seluruh game.
* screen: Membuat jendela utama tempat game akan ditampilkan.
* font: Menyiapkan berbagai objek font untuk teks, tombol, dan angka dengan ukuran dan gaya yang berbeda.

## 2. Kelas SudokuGame
Ini adalah kelas inti yang mengelola semua logika game, termasuk papan, status, dan algoritma.
```bash
class SudokuGame:
    def __init__(self):
        # ... (inisialisasi variabel) ...
        self.generate_puzzle()

    def load_puzzle_from_file(self, filename):
        # ... kode untuk membaca file ...

    def generate_puzzle(self):
        # ... kode untuk membuat teka-teki baru ...

    def is_valid(self, board, row, col, num):
        # ... kode untuk memeriksa aturan Sudoku ...

    def solve_sudoku(self, board):
        # ... algoritma backtracking untuk memecahkan teka-teki ...

    def get_hint(self, selected_cell=None):
        # ... kode untuk memberikan petunjuk ...

    def reset_current_game(self):
        # ... kode untuk mengatur ulang papan ...

    def reset_board(self):
        # ... kode untuk membuat papan baru ...

    def get_elapsed_time(self):
        # ... kode untuk menghitung waktu yang telah berlalu ...
```
* __init__: Metode konstruktor yang menginisialisasi papan game sebagai list 2D, melacak papan asli, sel yang dipilih, dan memulai pengatur waktu. generate_puzzle() dipanggil secara otomatis untuk membuat teka-teki pertama.
* load_puzzle_from_file: Membaca papan Sudoku dari file teks (.txt).
* generate_puzzle: Membuat teka-teki Sudoku baru yang dapat dipecahkan. Ia menggunakan solve_sudoku untuk membuat papan yang terpecahkan, lalu menghapus sejumlah angka secara acak.
* is_valid: Memeriksa apakah suatu angka valid untuk ditempatkan pada sel tertentu, dengan memeriksa baris, kolom, dan kotak 3x3.
* solve_sudoku: Menerapkan algoritma backtracking rekursif untuk menemukan solusi untuk teka-teki.
* get_hint: Menyediakan petunjuk dengan menemukan angka yang benar untuk sel yang dipilih.
* reset_current_game: Mengembalikan papan ke keadaan awal teka-teki.
* reset_board: Memulai permainan yang benar-benar baru.
* get_elapsed_time: Menghitung dan mengembalikan waktu yang telah berlalu dalam format MM:SS.

## 3. Fungsi Gambar (Draw Functions)
Fungsi-fungsi ini bertanggung jawab untuk rendering grafis dan tata letak UI.

```bash
def draw_grid():
    # ... kode untuk menggambar garis-garis grid
def draw_numbers(game):
    # ... kode untuk menggambar angka
def draw_selected_cell(selected_cell):
    # ... kode untuk menggambar kotak di sel yang dipilih
def draw_number_pad():
    # ... kode untuk menggambar tombol angka
def draw_hint_button():
    # ... kode untuk menggambar tombol petunjuk
def draw_action_buttons():
    # ... kode untuk menggambar tombol tindakan
def open_file_dialog():
    # ... kode untuk membuka dialog file tkinter
def draw_timer():
    # ... kode untuk menggambar pengatur waktu
```
* draw_grid: Menggambar grid Sudoku 9x9, menggunakan garis tebal untuk memisahkan setiap kotak 3x3.
* draw_numbers: Menampilkan angka-angka di papan, menggunakan warna yang berbeda untuk angka bawaan (BLACK) dan angka yang dimasukkan pengguna (biru tua dan tebal).
* draw_selected_cell: Menyoroti sel yang sedang dipilih dengan batas merah.
* draw_number_pad: Menggambar tombol angka 1-9 di sisi kanan layar.
* draw_hint_button: Menggambar tombol "Get Hint".
* draw_action_buttons: Menggambar tombol "Upload", "Reset", "Solution", dan "New".
* open_file_dialog: Memanggil fungsi tkinter untuk menampilkan jendela sistem untuk memilih file.
* draw_timer: Menggambar tampilan pengatur waktu di layar.

## 4. Fungsi Interaksi (Event Handling)
Fungsi-fungsi ini memproses input dari pengguna, baik dari mouse maupun keyboard.
```bash
def handle_click(pos, game):
    # ... kode untuk mendeteksi klik mouse pada sel atau tombol
def handle_number_input(key, game):
    # ... kode untuk menangani input keyboard
```
* handle_click: Menerima posisi klik mouse. Jika klik berada di dalam grid, ia memilih sel yang diklik. Jika klik berada di atas tombol, ia memicu tindakan yang terkait dengan tombol tersebut (misalnya, memasukkan angka atau memulai fungsi game).
* handle_number_input: Menerima masukan dari keyboard. Jika sebuah sel telah dipilih, menekan tombol angka akan memasukkan angka, sementara tombol seperti Backspace akan menghapus angka.

## 5. Fungsi Utama
Ini adalah fungsi yang menjalankan seluruh siklus game.

```bash
def main():
    global game
    clock = pygame.time.Clock()
    game = SudokuGame()
    running = True

    while running:
        # Loop utama event Pygame
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                handle_click(event.pos, game)
            elif event.type == pygame.KEYDOWN:
                handle_number_input(event.key, game)

        # Drawing loop
        screen.fill((245, 245, 245))
        draw_grid()
        draw_selected_cell(game.selected_cell)
        draw_numbers(game)
        draw_number_pad()
        draw_hint_button()
        draw_action_buttons()
        draw_timer()
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
```
* main(): Fungsi utama yang memuat game, menangani loop game, dan mengelola semua event.
* while running: Loop game utama yang terus berjalan selama jendela game terbuka.
* for event in pygame.event.get(): Menerima semua event (klik, tombol, keluar) dan mengirimkannya ke fungsi handle_... yang sesuai.
* Loop Drawing: Dalam setiap iterasi, ia membersihkan layar (screen.fill()) dan memanggil semua fungsi draw_... untuk memperbarui tampilan. pygame.display.flip() membuat perubahan terlihat di layar.
* clock.tick(60): Membatasi frame rate game menjadi 60 frame per detik untuk memastikan performa yang konsisten.
* pygame.quit(): Menutup jendela dan keluar dari Pygame ketika loop game berakhir.
* if __name__ == "__main__":: Konstruksi Python standar yang memastikan main() hanya dijalankan saat skrip dieksekusi secara langsung.
