import pygame
import random
import copy
import time
import tkinter as tk
from tkinter import filedialog

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 650
GRID_SIZE = 450
CELL_SIZE = GRID_SIZE // 9
MARGIN = 30
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_GRAY = (240, 240, 240)
YELLOW = (255, 204, 0)
LIGHT_YELLOW = (255, 235, 205)
BLUE = (66, 133, 244)
LIGHT_BLUE = (173, 216, 230)
GREEN = (76, 175, 80)
PINK = (236, 64, 122)
LIGHT_PINK = (255, 240, 245)
RED = (220, 53, 69)
DARK_RED = (139, 0, 0)
LIGHT_RED = (255, 182, 193)

# Create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Game")

# Font setup
title_font = pygame.font.SysFont('Arial', 16)
button_font = pygame.font.SysFont('Arial', 20, bold=True)
number_font = pygame.font.SysFont('Arial', 28)
timer_font = pygame.font.SysFont('Arial', 14)

class SudokuGame:
    def __init__(self):
        self.board = [[0] * 9 for _ in range(9)]
        self.original_board = None
        self.current_puzzle = None  # Store current puzzle for reset
        self.selected_cell = None
        self.start_time = time.time()
        self.paused = False
        self.pause_time = 0
        self.generate_puzzle()
        
    def load_puzzle_from_file(self, filename):
        """Load puzzle from text file"""
        try:
            with open(filename, 'r') as file:
                lines = file.readlines()
                
            # Clear current board
            self.board = [[0] * 9 for _ in range(9)]
            
            for i, line in enumerate(lines[:9]):  # Only read first 9 lines
                line = line.strip()
                for j, char in enumerate(line[:9]):  # Only read first 9 characters
                    if char.isdigit():
                        self.board[i][j] = int(char)
            
            # Store as original board and current puzzle
            self.original_board = copy.deepcopy(self.board)
            self.current_puzzle = copy.deepcopy(self.board)
            self.selected_cell = None
            self.start_time = time.time()
            self.paused = False
            self.pause_time = 0
            return True
            
        except Exception as e:
            print(f"Error loading file: {e}")
            return False
        
    def generate_puzzle(self):
        # Generate a solved board first
        self.solve_sudoku(self.board)
        
        # Store the solved board and create the puzzle
        solved_board = copy.deepcopy(self.board)
        cells_to_remove = random.randint(40, 50)  # Number of cells to remove
        
        while cells_to_remove > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                cells_to_remove -= 1
        
        # Store original puzzle (not the solved one) and current puzzle
        self.original_board = copy.deepcopy(self.board)
        self.current_puzzle = copy.deepcopy(self.board)
    
    def is_valid(self, board, row, col, num):
        # Check row
        for x in range(9):
            if board[row][x] == num:
                return False
                
        # Check column
        for x in range(9):
            if board[x][col] == num:
                return False
                
        # Check 3x3 box
        start_row = row - row % 3
        start_col = col - col % 3
        for i in range(3):
            for j in range(3):
                if board[i + start_row][j + start_col] == num:
                    return False
                    
        return True
    
    def solve_sudoku(self, board):
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)  # Randomize for variety
                    for num in nums:
                        if self.is_valid(board, i, j, num):
                            board[i][j] = num
                            if self.solve_sudoku(board):
                                return True
                            board[i][j] = 0
                    return False
        return True
    
    def get_hint(self, selected_cell=None):
        # If a cell is selected, give hint for that specific cell
        if selected_cell:
            row, col = selected_cell
            # Only give hint if the cell is empty and not an original number
            if self.board[row][col] == 0 and (not self.original_board or self.original_board[row][col] == 0):
                for num in range(1, 10):
                    if self.is_valid(self.board, row, col, num):
                        return (row, col, num)
            return None
        
        # If no cell selected, find a random empty cell (old behavior)
        empty_cells = []
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    empty_cells.append((i, j))
        
        if empty_cells:
            row, col = random.choice(empty_cells)
            for num in range(1, 10):
                if self.is_valid(self.board, row, col, num):
                    return (row, col, num)
        return None
    
    def reset_current_game(self):
        """Reset current game to original puzzle state"""
        if self.current_puzzle:
            self.board = copy.deepcopy(self.current_puzzle)
            self.selected_cell = None
            # Don't reset timer, keep it running
    
    def reset_board(self):
        """Generate completely new puzzle"""
        self.board = [[0] * 9 for _ in range(9)]
        self.original_board = None
        self.current_puzzle = None
        self.selected_cell = None
        self.start_time = time.time()
        self.paused = False
        self.pause_time = 0
        self.generate_puzzle()
        
    def get_elapsed_time(self):
        """Calculate elapsed time since game started"""
        if not self.paused:
            elapsed = int(time.time() - self.start_time)
        else:
            elapsed = int(self.pause_time - self.start_time)
        
        minutes = elapsed // 60
        seconds = elapsed % 60
        return f"{minutes:02d}:{seconds:02d}"

def draw_grid():
    # Fill each cell with white background first
    for i in range(9):
        for j in range(9):
            cell_rect = pygame.Rect(MARGIN + j * CELL_SIZE + 1, MARGIN + i * CELL_SIZE + 1, 
                                   CELL_SIZE - 2, CELL_SIZE - 2)
            pygame.draw.rect(screen, WHITE, cell_rect)
    
    # Draw the main grid lines
    for i in range(10):
        line_width = 3 if i % 3 == 0 else 1
        pygame.draw.line(screen, BLACK, 
                         (MARGIN, MARGIN + i * CELL_SIZE), 
                         (MARGIN + GRID_SIZE, MARGIN + i * CELL_SIZE), line_width)
        pygame.draw.line(screen, BLACK, 
                         (MARGIN + i * CELL_SIZE, MARGIN), 
                         (MARGIN + i * CELL_SIZE, MARGIN + GRID_SIZE), line_width)

def draw_numbers(game):
    for i in range(9):
        for j in range(9):
            if game.board[i][j] != 0:
                # Different colors for original vs user input
                if game.original_board and game.original_board[i][j] != 0:
                    color = BLACK  # Original numbers in black
                    font_to_use = number_font
                else:
                    # User input in dark blue with bold font for better visibility
                    color = (0, 0, 139)  # Dark blue for user input
                    font_to_use = pygame.font.SysFont('Arial', 30, bold=True)  # Larger, bold font for user input
                
                text = font_to_use.render(str(game.board[i][j]), True, color)
                text_rect = text.get_rect()
                text_rect.center = (MARGIN + j * CELL_SIZE + CELL_SIZE // 2, 
                                  MARGIN + i * CELL_SIZE + CELL_SIZE // 2)
                
                # Add stronger outline for user input numbers for maximum contrast
                if game.original_board and game.original_board[i][j] == 0:
                    # Create stronger outline effect for user input
                    outline_color = WHITE
                    # Double outline for better visibility
                    for dx, dy in [(-2,-2), (-2,-1), (-2,0), (-2,1), (-2,2),
                                  (-1,-2), (-1,-1), (-1,0), (-1,1), (-1,2),
                                  (0,-2), (0,-1), (0,1), (0,2),
                                  (1,-2), (1,-1), (1,0), (1,1), (1,2),
                                  (2,-2), (2,-1), (2,0), (2,1), (2,2)]:
                        outline_text = font_to_use.render(str(game.board[i][j]), True, outline_color)
                        outline_rect = outline_text.get_rect()
                        outline_rect.center = (text_rect.centerx + dx, text_rect.centery + dy)
                        screen.blit(outline_text, outline_rect)
                
                screen.blit(text, text_rect)

def draw_selected_cell(selected_cell):
    if selected_cell:
        row, col = selected_cell
        rect = pygame.Rect(MARGIN + col * CELL_SIZE + 2, MARGIN + row * CELL_SIZE + 2, 
                          CELL_SIZE - 4, CELL_SIZE - 4)
        # Use light red background for better visibility
        pygame.draw.rect(screen, (255, 230, 230), rect)  # Light red background
        pygame.draw.rect(screen, RED, rect, 4)  # Red border for selection

def draw_number_pad():
    # Main control panel background - larger and more attractive
    panel_rect = pygame.Rect(GRID_SIZE + MARGIN + 20, MARGIN, 170, 200)
    pygame.draw.rect(screen, LIGHT_GRAY, panel_rect)
    pygame.draw.rect(screen, BLACK, panel_rect, 3)
    
    # Number pad section background - red background only for number buttons area
    number_pad_rect = pygame.Rect(GRID_SIZE + MARGIN + 30, MARGIN + 10, 150, 150)
    pygame.draw.rect(screen, RED, number_pad_rect)
    pygame.draw.rect(screen, DARK_RED, number_pad_rect, 2)
    
    # Number buttons in a 3x3 grid - positioned inside the red background
    numbers = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    button_size = 40
    button_spacing = 8
    start_x = GRID_SIZE + MARGIN + 40
    start_y = MARGIN + 20
    
    for i, row in enumerate(numbers):
        for j, num in enumerate(row):
            btn_x = start_x + j * (button_size + button_spacing)
            btn_y = start_y + i * (button_size + button_spacing)
            btn_rect = pygame.Rect(btn_x, btn_y, button_size, button_size)
            
            # Button background with gradient effect
            pygame.draw.rect(screen, WHITE, btn_rect)
            pygame.draw.rect(screen, GRAY, btn_rect, 1)
            # Add subtle shadow
            shadow_rect = pygame.Rect(btn_x + 2, btn_y + 2, button_size, button_size)
            pygame.draw.rect(screen, (200, 200, 200), shadow_rect)
            pygame.draw.rect(screen, WHITE, btn_rect)
            pygame.draw.rect(screen, BLACK, btn_rect, 2)
            
            # Number text
            text = button_font.render(str(num), True, BLACK)
            text_rect = text.get_rect(center=btn_rect.center)
            screen.blit(text, text_rect)

def draw_hint_button():
    # Hint button - positioned below the red background area
    hint_rect = pygame.Rect(GRID_SIZE + MARGIN + 20, MARGIN + 220, 170, 40)
    # Add gradient effect
    pygame.draw.rect(screen, LIGHT_YELLOW, hint_rect)
    pygame.draw.rect(screen, YELLOW, hint_rect)
    pygame.draw.rect(screen, BLACK, hint_rect, 2)
    
    # Show different text based on whether a cell is selected
    if game.selected_cell:
        hint_text = button_font.render("💡 Get Hint", True, BLACK)
    else:
        hint_text = button_font.render("💡 Select Cell", True, GRAY)
    
    hint_text_rect = hint_text.get_rect(center=hint_rect.center)
    screen.blit(hint_text, hint_text_rect)

def draw_action_buttons():
    # Action buttons - arranged in 2 rows, positioned lower
    button_width = 80
    button_height = 35
    button_spacing = 10
    start_x = GRID_SIZE + MARGIN + 20
    
    # First row - moved further down
    row1_y = MARGIN + 280
    
    # Upload button with icon
    upload_btn = pygame.Rect(start_x, row1_y, button_width, button_height)
    pygame.draw.rect(screen, GREEN, upload_btn)
    pygame.draw.rect(screen, BLACK, upload_btn, 2)
    upload_text = title_font.render("📁 Upload", True, WHITE)
    upload_text_rect = upload_text.get_rect(center=upload_btn.center)
    screen.blit(upload_text, upload_text_rect)
    
    # Reset button with icon
    reset_btn = pygame.Rect(start_x + button_width + button_spacing, row1_y, button_width, button_height)
    pygame.draw.rect(screen, BLUE, reset_btn)
    pygame.draw.rect(screen, BLACK, reset_btn, 2)
    reset_text = title_font.render("🔄 Reset", True, WHITE)
    reset_text_rect = reset_text.get_rect(center=reset_btn.center)
    screen.blit(reset_text, reset_text_rect)
    
    # Second row
    row2_y = row1_y + button_height + button_spacing
    
    # Solution button with icon
    solution_btn = pygame.Rect(start_x, row2_y, button_width, button_height)
    pygame.draw.rect(screen, PINK, solution_btn)
    pygame.draw.rect(screen, BLACK, solution_btn, 2)
    solution_text = title_font.render("✨ Solution", True, WHITE)
    solution_text_rect = solution_text.get_rect(center=solution_btn.center)
    screen.blit(solution_text, solution_text_rect)
    
    # New Game button with icon
    new_game_btn = pygame.Rect(start_x + button_width + button_spacing, row2_y, button_width, button_height)
    pygame.draw.rect(screen, DARK_RED, new_game_btn)
    pygame.draw.rect(screen, BLACK, new_game_btn, 2)
    new_game_text = title_font.render("🎮 New", True, WHITE)
    new_game_text_rect = new_game_text.get_rect(center=new_game_btn.center)
    screen.blit(new_game_text, new_game_text_rect)

def open_file_dialog():
    """Open file dialog to select puzzle file"""
    # Hide pygame window temporarily
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    
    # Open file dialog
    filename = filedialog.askopenfilename(
        title="Select Sudoku Puzzle File",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    
    root.destroy()
    return filename

def draw_timer():
    # Timer with better styling
    timer_bg = pygame.Rect(MARGIN, MARGIN + GRID_SIZE + 20, 200, 40)
    pygame.draw.rect(screen, WHITE, timer_bg)
    pygame.draw.rect(screen, BLACK, timer_bg, 3)
    
    # Add inner shadow effect
    inner_bg = pygame.Rect(MARGIN + 3, MARGIN + GRID_SIZE + 23, 194, 34)
    pygame.draw.rect(screen, LIGHT_GRAY, inner_bg)
    
    timer_text = timer_font.render(f"⏱️ Time: {game.get_elapsed_time()}", True, BLACK)
    timer_text_rect = timer_text.get_rect(center=timer_bg.center)
    screen.blit(timer_text, timer_text_rect)

def handle_click(pos, game):
    x, y = pos
    
    # Grid click - allow clicking on any empty cell
    if MARGIN <= x <= MARGIN + GRID_SIZE and MARGIN <= y <= MARGIN + GRID_SIZE:
        col = (x - MARGIN) // CELL_SIZE
        row = (y - MARGIN) // CELL_SIZE
        if 0 <= row < 9 and 0 <= col < 9:
            game.selected_cell = (row, col)
            print(f"Selected cell: {row}, {col}")  # Debug print
            return
    
    # Number pad clicks - updated coordinates
    button_size = 40
    button_spacing = 8
    start_x = GRID_SIZE + MARGIN + 40
    start_y = MARGIN + 20
    
    for i in range(3):
        for j in range(3):
            btn_x = start_x + j * (button_size + button_spacing)
            btn_y = start_y + i * (button_size + button_spacing)
            btn_rect = pygame.Rect(btn_x, btn_y, button_size, button_size)
            
            if btn_rect.collidepoint(pos):
                num = i * 3 + j + 1
                print(f"Number button clicked: {num}")  # Debug print
                if game.selected_cell:
                    r, c = game.selected_cell
                    print(f"Trying to place {num} at ({r}, {c})")  # Debug print
                    print(f"Original board at ({r}, {c}): {game.original_board[r][c]}")  # Debug print
                    # Only allow input on non-original cells
                    if game.original_board[r][c] == 0:
                        game.board[r][c] = num
                        print(f"Placed {num} at ({r}, {c})")  # Debug print
                    else:
                        print(f"Cannot modify original number at ({r}, {c})")  # Debug print
                return
    
    # Hint button - updated coordinates
    hint_rect = pygame.Rect(GRID_SIZE + MARGIN + 20, MARGIN + 220, 170, 40)
    if hint_rect.collidepoint(pos):
        # Only work if a cell is selected
        if game.selected_cell:
            hint = game.get_hint(game.selected_cell)
            if hint:
                row, col, num = hint
                game.board[row][col] = num
                print(f"Hint: placed {num} at ({row}, {col})")
            else:
                print("No hint available for this cell (already filled or invalid)")
        else:
            print("Please select a cell first to get a hint")
        return
    
    # Button coordinates for new layout - updated positions
    button_width = 80
    button_height = 35
    button_spacing = 10
    start_x = GRID_SIZE + MARGIN + 20
    row1_y = MARGIN + 280
    row2_y = row1_y + button_height + button_spacing
    
    # Upload button
    upload_btn = pygame.Rect(start_x, row1_y, button_width, button_height)
    if upload_btn.collidepoint(pos):
        filename = open_file_dialog()
        if filename:
            success = game.load_puzzle_from_file(filename)
            if success:
                print(f"Successfully loaded puzzle from {filename}")
            else:
                print(f"Failed to load puzzle from {filename}")
        return
    
    # Reset button
    reset_btn = pygame.Rect(start_x + button_width + button_spacing, row1_y, button_width, button_height)
    if reset_btn.collidepoint(pos):
        game.reset_current_game()
        print("Game reset to original puzzle state")
        return
    
    # Solution button
    solution_btn = pygame.Rect(start_x, row2_y, button_width, button_height)
    if solution_btn.collidepoint(pos):
        game.solve_sudoku(game.board)
        print("Puzzle solved")
        return
    
    # New Game button
    new_game_btn = pygame.Rect(start_x + button_width + button_spacing, row2_y, button_width, button_height)
    if new_game_btn.collidepoint(pos):
        game.reset_board()
        print("New game generated")
        return

def handle_number_input(key, game):
    if game.selected_cell:
        row, col = game.selected_cell
        print(f"Key pressed for cell ({row}, {col}): {key}")  # Debug print
        # Only allow input on non-original cells
        if game.original_board[row][col] == 0:
            if key >= pygame.K_1 and key <= pygame.K_9:
                num = key - pygame.K_0
                game.board[row][col] = num
                print(f"Keyboard input: placed {num} at ({row}, {col})")  # Debug print
            elif key == pygame.K_BACKSPACE or key == pygame.K_DELETE or key == pygame.K_0:
                game.board[row][col] = 0
                print(f"Cleared cell ({row}, {col})")  # Debug print
        else:
            print(f"Cannot modify original number at ({row}, {col})")  # Debug print

def main():
    global game
    clock = pygame.time.Clock()
    game = SudokuGame()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    handle_click(event.pos, game)
                
            elif event.type == pygame.KEYDOWN:
                handle_number_input(event.key, game)
        
        # Clear screen with a nice background color
        screen.fill((245, 245, 245))  # Light gray background
        
        # Draw all components in correct order
        draw_grid()
        draw_selected_cell(game.selected_cell)  # Draw selected cell BEFORE numbers
        draw_numbers(game)
        draw_number_pad()
        draw_hint_button()
        draw_action_buttons()
        draw_timer()
        
        # Update display
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()
