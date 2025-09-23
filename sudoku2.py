import pygame
import sys
import random
import tkinter as tk
from tkinter import filedialog
import os

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 700
WINDOW_HEIGHT = 850
GRID_SIZE = 9
CELL_SIZE = 45
GRID_WIDTH = CELL_SIZE * GRID_SIZE
GRID_HEIGHT = CELL_SIZE * GRID_SIZE
GRID_X = (WINDOW_WIDTH - GRID_WIDTH) // 2
GRID_Y = 150

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
BLUE = (70, 130, 180)
DARK_BLUE = (25, 25, 112)
BUTTON_BLUE = (65, 105, 225)
BUTTON_HOVER = (100, 149, 237)
GREEN = (34, 139, 34)
ORANGE = (255, 165, 0)
RED = (220, 20, 60)
HINT_COLOR = (255, 215, 0)

# Fonts
font_large = pygame.font.Font(None, 36)
font_medium = pygame.font.Font(None, 28)
font_small = pygame.font.Font(None, 20)

class SudokuSolver:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Sudoku Solver")
        self.clock = pygame.time.Clock()
        
        # Initialize grid (0 means empty cell)
        self.grid = [[0 for _ in range(9)] for _ in range(9)]
        self.original_grid = [[0 for _ in range(9)] for _ in range(9)]
        self.solution_grid = [[0 for _ in range(9)] for _ in range(9)]
        self.hint_cells = set()  # Cells that have been given as hints
        self.selected_cell = None
        self.grid_size = 9  # Default grid size
        
        # Button rectangles - positioned below title in one row
        button_width = 60
        button_height = 35
        button_spacing = 10
        total_buttons_width = 4 * button_width + 3 * button_spacing
        start_x = (WINDOW_WIDTH - total_buttons_width) // 2
        button_y = 70  # Below the title
        
        self.size_buttons = [
            {"rect": pygame.Rect(start_x, button_y, button_width, button_height), "text": "4 x 4", "size": 4},
            {"rect": pygame.Rect(start_x + (button_width + button_spacing), button_y, button_width, button_height), "text": "6 x 6", "size": 6},
            {"rect": pygame.Rect(start_x + 2 * (button_width + button_spacing), button_y, button_width, button_height), "text": "8 x 8", "size": 8},
            {"rect": pygame.Rect(start_x + 3 * (button_width + button_spacing), button_y, button_width, button_height), "text": "9 x 9", "size": 9}
        ]
        
        # First row of control buttons (Reset, Solve, Clear)
        self.control_buttons_row1 = [
            {"rect": pygame.Rect(GRID_X, GRID_Y + GRID_HEIGHT + 30, 80, 35), "text": "Reset", "action": "reset", "color": GRAY},
            {"rect": pygame.Rect(GRID_X + 100, GRID_Y + GRID_HEIGHT + 30, 80, 35), "text": "Solve", "action": "solve", "color": BUTTON_BLUE},
            {"rect": pygame.Rect(GRID_X + 200, GRID_Y + GRID_HEIGHT + 30, 80, 35), "text": "Clear", "action": "clear", "color": RED}
        ]
        
        # Second row of control buttons (New Game, Upload, Hint, Check)
        self.control_buttons_row2 = [
            {"rect": pygame.Rect(GRID_X - 15, GRID_Y + GRID_HEIGHT + 80, 90, 35), "text": "New Game", "action": "new_game", "color": GREEN},
            {"rect": pygame.Rect(GRID_X + 85, GRID_Y + GRID_HEIGHT + 80, 80, 35), "text": "Upload", "action": "upload", "color": ORANGE},
            {"rect": pygame.Rect(GRID_X + 175, GRID_Y + GRID_HEIGHT + 80, 70, 35), "text": "Hint", "action": "hint", "color": HINT_COLOR},
            {"rect": pygame.Rect(GRID_X + 255, GRID_Y + GRID_HEIGHT + 80, 80, 35), "text": "Check", "action": "check", "color": BLUE}
        ]
        
        self.running = True
        self.status_message = ""
        self.message_color = BLACK
        
        # Timer functionality
        self.timer_running = False
        self.timer_start_time = 0
        self.timer_elapsed = 0
        self.timer_paused_time = 0
        
        # Timer button
        self.timer_button = {"rect": pygame.Rect(WINDOW_WIDTH - 120, 70, 100, 35), "text": "Start Timer", "action": "timer"}
        
        # Predefined Sudoku puzzles for different difficulties
        self.sample_puzzles = {
            'easy': [
                "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
                "406000027000000000000000000000000000000000000000000000000000000634000000005000000"
            ],
            'medium': [
                "020608000580009700000040000370000500600000004008000013000020000009800036000306090",
                "300020000009600500020005008050600000008000300000003010900400060003008700000070004"
            ],
            'hard': [
                "000000907000420180000705026100904000050000040000507009920108000034059000507000000",
                "020000000000600003074080000000003002080040070600500000000010780500009000000000040"
            ]
        }

    def start_timer(self):
        """Start the game timer"""
        if not self.timer_running:
            self.timer_start_time = pygame.time.get_ticks()
            self.timer_running = True
            self.status_message = "Timer started!"
            self.message_color = GREEN
    
    def pause_timer(self):
        """Pause/Resume the game timer"""
        if self.timer_running:
            # Pause timer
            self.timer_paused_time = pygame.time.get_ticks() - self.timer_start_time + self.timer_elapsed
            self.timer_running = False
            self.status_message = "Timer paused"
            self.message_color = ORANGE
        else:
            # Resume timer
            self.timer_elapsed = self.timer_paused_time
            self.timer_start_time = pygame.time.get_ticks()
            self.timer_running = True
            self.status_message = "Timer resumed"
            self.message_color = GREEN
    
    def reset_timer(self):
        """Reset the game timer"""
        self.timer_running = False
        self.timer_start_time = 0
        self.timer_elapsed = 0
        self.timer_paused_time = 0
        self.status_message = "Timer reset"
        self.message_color = BLUE
    
    def get_timer_text(self):
        """Get current timer display text"""
        if self.timer_running:
            current_time = pygame.time.get_ticks()
            total_elapsed = (current_time - self.timer_start_time + self.timer_elapsed) // 1000
        else:
            total_elapsed = self.timer_paused_time // 1000 if self.timer_paused_time > 0 else 0
        
        minutes = total_elapsed // 60
        seconds = total_elapsed % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_timer_button_text(self):
        """Get timer button text based on current state"""
        if self.timer_running:
            return "Pause"
        elif self.timer_paused_time > 0:
            return "Resume"
        else:
            return "Start Timer"

    def string_to_grid(self, puzzle_string):
        """Convert string format to 2D grid"""
        grid = [[0 for _ in range(9)] for _ in range(9)]
        for i in range(81):
            if i < len(puzzle_string):
                row = i // 9
                col = i % 9
                grid[row][col] = int(puzzle_string[i])
        return grid

    def grid_to_string(self, grid):
        """Convert 2D grid to string format"""
        return ''.join(str(grid[i][j]) for i in range(9) for j in range(9))

    def generate_random_puzzle(self):
        """Generate a random puzzle from predefined puzzles"""
        difficulty = random.choice(['easy', 'medium', 'hard'])
        puzzle_string = random.choice(self.sample_puzzles[difficulty])
        return self.string_to_grid(puzzle_string), difficulty

    def is_valid_move(self, grid, row, col, num):
        # Check row
        for x in range(self.grid_size):
            if grid[row][x] == num:
                return False
        
        # Check column
        for x in range(self.grid_size):
            if grid[x][col] == num:
                return False
        
        # Check 3x3 box (for 9x9) or appropriate box for other sizes
        if self.grid_size == 9:
            box_size = 3
        elif self.grid_size == 6:
            box_size = 2
        elif self.grid_size == 4:
            box_size = 2
        else:  # 8x8
            box_size = 4
            
        start_row = row - row % box_size
        start_col = col - col % box_size
        
        for i in range(box_size):
            for j in range(box_size):
                if grid[i + start_row][j + start_col] == num:
                    return False
        
        return True

    def solve_sudoku(self, grid):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if grid[i][j] == 0:
                    for num in range(1, self.grid_size + 1):
                        if self.is_valid_move(grid, i, j, num):
                            grid[i][j] = num
                            if self.solve_sudoku(grid):
                                return True
                            grid[i][j] = 0
                    return False
        return True

    def get_hint(self):
        """Provide a hint by filling one empty cell"""
        # Check if there are any empty cells first
        empty_cells = []
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.grid[i][j] == 0:
                    empty_cells.append((i, j))
        
        if not empty_cells:
            self.status_message = "No hints available - puzzle is complete!"
            self.message_color = GREEN
            return False
        
        # Create or update solution grid
        self.solution_grid = [row[:] for row in self.grid]
        if not self.solve_sudoku(self.solution_grid):
            self.status_message = "Cannot provide hint - no valid solution exists!"
            self.message_color = RED
            return False
        
        # Choose which cell to give hint for
        target_cell = None
        
        # If a cell is selected and it's empty, use that cell
        if (self.selected_cell and 
            self.selected_cell[0] < self.grid_size and 
            self.selected_cell[1] < self.grid_size and
            self.grid[self.selected_cell[0]][self.selected_cell[1]] == 0):
            target_cell = self.selected_cell
        else:
            # Otherwise, use the first empty cell
            target_cell = empty_cells[0]
        
        if target_cell:
            row, col = target_cell
            hint_value = self.solution_grid[row][col]
            
            # Fill the cell with the hint
            self.grid[row][col] = hint_value
            self.hint_cells.add((row, col))
            
            self.status_message = f"Hint: Cell ({row+1},{col+1}) = {hint_value}"
            self.message_color = HINT_COLOR
            return True
        
        self.status_message = "Cannot provide hint at this time"
        self.message_color = RED
        return False

    def check_solution(self):
        """Check if current solution is correct"""
        errors = 0
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.grid[i][j] != 0:
                    # Temporarily remove the number to check if it's valid
                    temp = self.grid[i][j]
                    self.grid[i][j] = 0
                    if not self.is_valid_move(self.grid, i, j, temp):
                        errors += 1
                    self.grid[i][j] = temp
        
        if errors == 0:
            # Check if puzzle is complete
            if all(self.grid[i][j] != 0 for i in range(self.grid_size) for j in range(self.grid_size)):
                self.timer_running = False  # Stop timer when puzzle is complete
                timer_text = self.get_timer_text()
                self.status_message = f"Congratulations! Puzzle solved in {timer_text}!"
                self.message_color = GREEN
            else:
                self.status_message = "So far so good! Keep going!"
                self.message_color = BLUE
        else:
            self.status_message = f"Found {errors} error(s). Check your solution!"
            self.message_color = RED

    def upload_puzzle(self):
        """Upload puzzle from text file"""
        # Hide pygame window temporarily
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        root.attributes('-topmost', True)  # Bring to front
        
        file_path = filedialog.askopenfilename(
            title="Select Sudoku Puzzle File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        root.destroy()
        
        if file_path:
            try:
                with open(file_path, 'r') as file:
                    content = file.read().strip()
                    
                # Try to parse as lines format
                lines = content.split('\n')
                if len(lines) == 9 and all(len(line) == 9 for line in lines):
                    # Line format (9 lines of 9 characters each)
                    for i, line in enumerate(lines):
                        for j, char in enumerate(line):
                            self.grid[i][j] = int(char) if char.isdigit() else 0
                            self.original_grid[i][j] = self.grid[i][j]
                else:
                    # Single string format
                    puzzle_string = ''.join(content.split())
                    if len(puzzle_string) == 81:
                        self.grid = self.string_to_grid(puzzle_string)
                        self.original_grid = [row[:] for row in self.grid]
                    else:
                        raise ValueError("Invalid format")
                
                # Reset solution and hints
                self.solution_grid = [[0 for _ in range(9)] for _ in range(9)]
                self.hint_cells.clear()
                self.reset_timer()  # Reset timer when uploading new puzzle
                self.status_message = "Puzzle loaded successfully!"
                self.message_color = GREEN
                
            except Exception as e:
                self.status_message = f"Error loading puzzle: {str(e)}"
                self.message_color = RED

    def new_game(self):
        """Generate a new random puzzle"""
        self.grid, difficulty = self.generate_random_puzzle()
        self.original_grid = [row[:] for row in self.grid]
        self.solution_grid = [[0 for _ in range(9)] for _ in range(9)]
        self.hint_cells.clear()
        self.reset_timer()  # Reset timer when starting new game
        self.status_message = f"New {difficulty} puzzle loaded!"
        self.message_color = GREEN

    def reset_grid(self):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                self.grid[i][j] = self.original_grid[i][j]
        self.hint_cells.clear()
        self.reset_timer()  # Reset timer when resetting grid
        self.status_message = "Grid reset to original state"
        self.message_color = BLUE

    def clear_grid(self):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                self.grid[i][j] = 0
                self.original_grid[i][j] = 0
        self.solution_grid = [[0 for _ in range(9)] for _ in range(9)]
        self.hint_cells.clear()
        self.reset_timer()  # Reset timer when clearing grid
        self.status_message = "Grid cleared"
        self.message_color = BLUE

    def change_grid_size(self, new_size):
        self.grid_size = new_size
        self.grid = [[0 for _ in range(new_size)] for _ in range(new_size)]
        self.original_grid = [[0 for _ in range(new_size)] for _ in range(new_size)]
        self.solution_grid = [[0 for _ in range(new_size)] for _ in range(new_size)]
        self.selected_cell = None
        self.hint_cells.clear()
        self.status_message = f"Changed to {new_size}x{new_size} grid"
        self.message_color = BLUE

    def get_cell_from_pos(self, pos):
        x, y = pos
        if GRID_X <= x <= GRID_X + GRID_WIDTH and GRID_Y <= y <= GRID_Y + GRID_HEIGHT:
            col = (x - GRID_X) // CELL_SIZE
            row = (y - GRID_Y) // CELL_SIZE
            if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
                return row, col
        return None

    def draw_grid(self):
        # Draw grid background
        grid_rect = pygame.Rect(GRID_X, GRID_Y, GRID_WIDTH, GRID_HEIGHT)
        pygame.draw.rect(self.screen, WHITE, grid_rect)
        pygame.draw.rect(self.screen, BLACK, grid_rect, 2)
        
        # Draw cells
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                x = GRID_X + j * CELL_SIZE
                y = GRID_Y + i * CELL_SIZE
                cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                
                # Highlight selected cell
                if self.selected_cell == (i, j):
                    pygame.draw.rect(self.screen, LIGHT_GRAY, cell_rect)
                
                # Highlight hint cells with yellow background
                if (i, j) in self.hint_cells:
                    pygame.draw.rect(self.screen, HINT_COLOR, cell_rect)
                
                # Draw cell border
                pygame.draw.rect(self.screen, BLACK, cell_rect, 1)
                
                # Draw number if present
                if self.grid[i][j] != 0:
                    # Different colors for different types of numbers
                    if (i, j) in self.hint_cells:
                        color = DARK_BLUE  # Hint numbers in dark blue
                    elif self.original_grid[i][j] != 0:
                        color = BLACK  # Original puzzle numbers in black
                    else:
                        color = BLUE  # User input in blue
                    
                    text = font_medium.render(str(self.grid[i][j]), True, color)
                    text_rect = text.get_rect(center=cell_rect.center)
                    self.screen.blit(text, text_rect)
        
        # Draw thick lines for boxes
        if self.grid_size == 9:
            box_size = 3
        elif self.grid_size == 6:
            box_size = 2
        elif self.grid_size == 4:
            box_size = 2
        else:  # 8x8
            box_size = 4
            
        for i in range(0, self.grid_size + 1, box_size):
            # Vertical lines
            x = GRID_X + i * CELL_SIZE
            pygame.draw.line(self.screen, BLACK, (x, GRID_Y), (x, GRID_Y + GRID_HEIGHT), 3)
            # Horizontal lines
            y = GRID_Y + i * CELL_SIZE
            pygame.draw.line(self.screen, BLACK, (GRID_X, y), (GRID_X + GRID_WIDTH, y), 3)

    def draw_buttons(self):
        mouse_pos = pygame.mouse.get_pos()
        
        # Draw size buttons
        for button in self.size_buttons:
            color = BUTTON_BLUE if button["size"] == self.grid_size else GRAY
            if button["rect"].collidepoint(mouse_pos):
                color = BUTTON_HOVER if button["size"] == self.grid_size else LIGHT_GRAY
            
            pygame.draw.rect(self.screen, color, button["rect"])
            pygame.draw.rect(self.screen, BLACK, button["rect"], 2)
            
            text_color = WHITE if button["size"] == self.grid_size else BLACK
            text = font_small.render(button["text"], True, text_color)
            text_rect = text.get_rect(center=button["rect"].center)
            self.screen.blit(text, text_rect)
        
        # Draw first row of control buttons
        for button in self.control_buttons_row1:
            color = button["color"]
            if button["rect"].collidepoint(mouse_pos):
                # Make color lighter on hover
                color = tuple(min(255, c + 30) for c in color)
            
            pygame.draw.rect(self.screen, color, button["rect"])
            pygame.draw.rect(self.screen, BLACK, button["rect"], 2)
            
            text_color = WHITE if button["color"] in [BUTTON_BLUE, GREEN, RED] else BLACK
            text = font_small.render(button["text"], True, text_color)
            text_rect = text.get_rect(center=button["rect"].center)
            self.screen.blit(text, text_rect)
        
        # Draw second row of control buttons
        for button in self.control_buttons_row2:
            color = button["color"]
            if button["rect"].collidepoint(mouse_pos):
                # Make color lighter on hover
                color = tuple(min(255, c + 30) for c in color)
            
            pygame.draw.rect(self.screen, color, button["rect"])
            pygame.draw.rect(self.screen, BLACK, button["rect"], 2)
            
            text_color = WHITE if button["color"] in [BUTTON_BLUE, GREEN, RED] else BLACK
            text = font_small.render(button["text"], True, text_color)
            text_rect = text.get_rect(center=button["rect"].center)
            self.screen.blit(text, text_rect)
        
        # Draw timer button
        timer_color = GREEN if not self.timer_running else ORANGE
        if self.timer_button["rect"].collidepoint(mouse_pos):
            timer_color = tuple(min(255, c + 30) for c in timer_color)
        
        pygame.draw.rect(self.screen, timer_color, self.timer_button["rect"])
        pygame.draw.rect(self.screen, BLACK, self.timer_button["rect"], 2)
        
        button_text = self.get_timer_button_text()
        text = font_small.render(button_text, True, WHITE)
        text_rect = text.get_rect(center=self.timer_button["rect"].center)
        self.screen.blit(text, text_rect)

    def draw_title(self):
        title = font_large.render("Sudoku Solver", True, BLACK)
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 40))
        self.screen.blit(title, title_rect)

    def draw_timer(self):
        """Draw the timer display"""
        timer_text = self.get_timer_text()
        timer_display = font_medium.render(f"Time: {timer_text}", True, BLACK)
        timer_rect = timer_display.get_rect(topleft=(20, 70))
        self.screen.blit(timer_display, timer_rect)

    def draw_status(self):
        if self.status_message:
            text = font_small.render(self.status_message, True, self.message_color)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 30))
            self.screen.blit(text, text_rect)

    def handle_number_input(self, key):
        if self.selected_cell:
            row, col = self.selected_cell
            if pygame.K_1 <= key <= pygame.K_9:
                num = key - pygame.K_0
                if num <= self.grid_size:
                    # Don't allow modifying original puzzle numbers or hint cells
                    if self.original_grid[row][col] == 0 and (row, col) not in self.hint_cells:
                        self.grid[row][col] = num
                        self.status_message = ""
            elif key == pygame.K_DELETE or key == pygame.K_BACKSPACE or key == pygame.K_0:
                # Don't allow deleting original puzzle numbers or hint numbers
                if self.original_grid[row][col] == 0 and (row, col) not in self.hint_cells:
                    self.grid[row][col] = 0
                    self.status_message = ""

    def handle_click(self, pos):
        # Check timer button
        if self.timer_button["rect"].collidepoint(pos):
            if self.timer_running:
                self.pause_timer()
            else:
                if self.timer_paused_time > 0:
                    self.pause_timer()  # Resume
                else:
                    self.start_timer()
            return
        
        # Check size buttons
        for button in self.size_buttons:
            if button["rect"].collidepoint(pos):
                self.change_grid_size(button["size"])
                return
        
        # Check first row control buttons (Reset, Solve, Clear)
        for button in self.control_buttons_row1:
            if button["rect"].collidepoint(pos):
                if button["action"] == "reset":
                    self.reset_grid()
                elif button["action"] == "solve":
                    grid_copy = [row[:] for row in self.grid]
                    if self.solve_sudoku(grid_copy):
                        self.grid = grid_copy
                        self.status_message = "Puzzle solved!"
                        self.message_color = GREEN
                    else:
                        self.status_message = "No solution exists!"
                        self.message_color = RED
                elif button["action"] == "clear":
                    self.clear_grid()
                return
        
        # Check second row control buttons (New Game, Upload, Hint, Check)
        for button in self.control_buttons_row2:
            if button["rect"].collidepoint(pos):
                if button["action"] == "new_game":
                    self.new_game()
                elif button["action"] == "upload":
                    self.upload_puzzle()
                elif button["action"] == "hint":
                    self.get_hint()
                elif button["action"] == "check":
                    self.check_solution()
                return
        
        # Check grid selection
        cell = self.get_cell_from_pos(pos)
        if cell:
            self.selected_cell = cell
            self.status_message = ""

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)
                elif event.type == pygame.KEYDOWN:
                    self.handle_number_input(event.key)
            
            # Clear screen
            self.screen.fill(WHITE)
            
            # Draw everything
            self.draw_title()
            self.draw_timer()
            self.draw_grid()
            self.draw_buttons()
            self.draw_status()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = SudokuSolver()
    game.run()
