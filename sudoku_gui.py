import tkinter as tk
from tkinter import messagebox, filedialog
import os

# ---------- SOLVER DAN HELPER ----------
def get_candidates(board, row, col):
    if board[row][col] != 0:
        return set()
    all_nums = set(range(1, 10))
    row_vals = {board[row][j] for j in range(9) if board[row][j] != 0}
    col_vals = {board[i][col] for i in range(9) if board[i][col] != 0}
    sr, sc = 3 * (row // 3), 3 * (col // 3)
    box_vals = {board[sr+i][sc+j] for i in range(3) for j in range(3) if board[sr+i][sc+j] != 0}
    return all_nums - (row_vals | col_vals | box_vals)

def find_best_empty(board):
    min_candidates = 10
    best_cell = None
    best_options = None
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                cand = get_candidates(board, i, j)
                if len(cand) == 0:
                    return None, None
                if len(cand) < min_candidates:
                    min_candidates = len(cand)
                    best_cell = (i, j)
                    best_options = cand
                    if min_candidates == 1:
                        break
        if min_candidates == 1:
            break
    return best_cell, best_options

def solve_sudoku(board):
    cell, candidates = find_best_empty(board)
    if cell is None:
        return candidates is not None
    row, col = cell
    for num in candidates:
        board[row][col] = num
        if solve_sudoku(board):
            return True
        board[row][col] = 0
    return False

def find_hint(board):
    """Cari sel dengan hanya 1 kandidat (naked single)"""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                cand = get_candidates(board, i, j)
                if len(cand) == 1:
                    return (i, j, list(cand)[0])
    return None

# ---------- GUI ----------
class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver - Advanced")
        self.original_board = [[0]*9 for _ in range(9)]  # Simpan keadaan awal
        self.entries = []
        self.create_grid()
        self.create_buttons()
        self.load_sample_puzzle()  # Mulai dengan contoh

    def create_grid(self):
        main_frame = tk.Frame(self.root, bg="black")
        main_frame.pack(padx=10, pady=10)
        self.entries = []
        for i in range(9):
            row_entries = []
            for j in range(9):
                frame = tk.Frame(main_frame, bg="black")
                frame.grid(row=i, column=j, padx=(0, 5) if j % 3 == 2 and j != 8 else 0,
                           pady=(0, 5) if i % 3 == 2 and i != 8 else 0)
                entry = tk.Entry(
                    frame,
                    width=2,
                    font=("Arial", 18, "bold"),
                    justify="center",
                    relief="flat",
                    bg="white"
                )
                entry.pack(padx=1, pady=1)
                row_entries.append(entry)
            self.entries.append(row_entries)

    def create_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        buttons = [
            ("New Game", self.new_game),
            ("Reset", self.reset_to_original),
            ("Hint", self.give_hint),
            ("Upload", self.upload_puzzle),
            ("Solve", self.solve_puzzle)
        ]

        for text, command in buttons:
            tk.Button(btn_frame, text=text, command=command, width=10, height=1).pack(side="left", padx=5)

    def get_board_from_entries(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                if val.isdigit() and 1 <= int(val) <= 9:
                    row.append(int(val))
                else:
                    row.append(0)
            board.append(row)
        return board

    def set_board_to_entries(self, board, readonly_original=True):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].config(state="normal", bg="white")
                self.entries[i][j].delete(0, tk.END)
                if board[i][j] != 0:
                    self.entries[i][j].insert(0, str(board[i][j]))
                if readonly_original and self.original_board[i][j] != 0:
                    self.entries[i][j].config(state="readonly", bg="#f0f0f0")

    def save_original_state(self, board):
        self.original_board = [row[:] for row in board]

    def load_sample_puzzle(self):
        sample = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        self.save_original_state(sample)
        self.set_board_to_entries(sample)

    def new_game(self):
        # Bisa diganti dengan generator puzzle acak di masa depan
        self.load_sample_puzzle()
        messagebox.showinfo("New Game", "Puzzle baru dimuat!")

    def reset_to_original(self):
        self.set_board_to_entries(self.original_board)
        messagebox.showinfo("Reset", "Kembali ke puzzle awal.")

    def give_hint(self):
        board = self.get_board_from_entries()
        hint = find_hint(board)
        if hint:
            i, j, num = hint
            board[i][j] = num
            self.entries[i][j].delete(0, tk.END)
            self.entries[i][j].insert(0, str(num))
            self.entries[i][j].config(bg="#d0f0d0")  # Highlight hint
            messagebox.showinfo("Hint", f"Sel ({i+1}, {j+1}) diisi dengan {num}.")
        else:
            messagebox.showwarning("Hint", "Tidak ada hint mudah ditemukan!")

    def upload_puzzle(self):
        file_path = filedialog.askopenfilename(
            title="Pilih file puzzle (.txt)",
            filetypes=[("Text files", "*.txt")]
        )
        if not file_path:
            return

        try:
            with open(file_path, 'r') as f:
                lines = f.readlines()
            if len(lines) < 9:
                raise ValueError("File harus memiliki minimal 9 baris.")

            board = []
            for i in range(9):
                line = lines[i].strip()
                # Hapus spasi, lalu ambil 9 karakter pertama
                digits = [c for c in line if c.isdigit()]
                if len(digits) < 9:
                    # Coba split by space
                    parts = line.split()
                    digits = [p for p in parts if p.isdigit()]
                if len(digits) < 9:
                    raise ValueError(f"Baris {i+1} tidak valid.")
                row = [int(d) if d != '0' else 0 for d in digits[:9]]
                board.append(row)

            self.save_original_state(board)
            self.set_board_to_entries(board)
            messagebox.showinfo("Upload", "Puzzle berhasil dimuat!")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memuat file:\n{str(e)}")

    def solve_puzzle(self):
        board = self.get_board_from_entries()
        if solve_sudoku([row[:] for row in board]):  # Cek solusi dulu
            solved_board = [row[:] for row in board]
            solve_sudoku(solved_board)  # Isi papan
            self.set_board_to_entries(solved_board, readonly_original=False)
            messagebox.showinfo("Solve", "Puzzle berhasil dipecahkan!")
        else:
            messagebox.showerror("Error", "Puzzle tidak valid atau tidak memiliki solusi.")

# ---------- JALANKAN APLIKASI ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()