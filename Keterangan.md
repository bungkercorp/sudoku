# Penjelasan Kode Sudoku (Baris per Baris)
Berikut adalah penjelasan rinci untuk setiap bagian dari kode game Sudoku, diatur berdasarkan fungsinya agar lebih mudah dipahami.

## 1. Inisialisasi dan Konstanta
Bagian ini menyiapkan lingkungan Pygame dan mendefinisikan variabel-variabel dasar yang digunakan di seluruh program.

'''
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
'''
