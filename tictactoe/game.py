"""Pygame interface. Draws the board and handles clicks.

No game rules live here: who won is asked to board.py,
where the AI plays is asked to ai.py.
"""
from pathlib import Path

import pygame

from tictactoe.board import new_board, winner, is_game_over, other_player
from tictactoe.ai import best_move

# Paths are relative to this file, so the game runs on any computer.
ASSETS = Path(__file__).resolve().parent.parent / "assets"

CELL = 100                      # size of one cell in pixels
WIDTH, HEIGHT = 3 * CELL, 4 * CELL  # 3x3 grid + 100 px bar at the bottom
PIECE_SIZE = 80                 # pieces are scaled to fit inside a cell

WHITE = (255, 255, 255)
RED = (200, 30, 30)
DARK = (20, 20, 20)

# Screens (a small state machine instead of nested while loops)
MENU, PLAYING, GAME_OVER = "menu", "playing", "game_over"

HUMAN, AI = "X", "O"            # in "vs AI" mode the human always starts
AI_DELAY_MS = 400               # small pause so you can see the AI "think"


def load_piece(filename):
    """Load a piece image, crop its transparent border and scale it."""
    image = pygame.image.load(ASSETS / filename).convert_alpha()
    image = image.subsurface(image.get_bounding_rect()).copy()
    return pygame.transform.smoothscale(image, (PIECE_SIZE, PIECE_SIZE))


def cell_to_pixels(index):
    """Top-left pixel where the piece of cell `index` (0-8) is drawn."""
    row, col = index // 3, index % 3
    offset = (CELL - PIECE_SIZE) // 2
    return col * CELL + offset, row * CELL + offset


def pixels_to_cell(x, y):
    """Cell index (0-8) under the mouse, or None if outside the grid."""
    if not (0 <= x < WIDTH and 0 <= y < 3 * CELL):
        return None
    return (y // CELL) * 3 + (x // CELL)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tic-Tac-Toe: Cow vs Pig")
        self.clock = pygame.time.Clock()

        self.background = pygame.transform.smoothscale(
            pygame.image.load(ASSETS / "background.jpg").convert(), (WIDTH, HEIGHT)
        )
        self.pieces = {"X": load_piece("cow.png"), "O": load_piece("pig.png")}
        self.names = {"X": "Cow", "O": "Pig"}
        self.wins = {"X":0,"O":0}

        self.big_font = pygame.font.Font(None, 64)
        self.font = pygame.font.Font(None, 40)

        self.state = MENU
        self.vs_ai = False
        self.buttons = {} 
        self.reset()

    # ---------- game state ----------

    def reset(self):
        self.board = new_board()
        self.current = "X"
        self.ai_move_at = None

    def play(self, index):
        """Put the current player's piece on `index`, then switch turns."""
        self.board[index] = self.current
        if is_game_over(self.board):
            win=winner(self.board)
            if win != None: self.wins[win]+=1
            self.state = GAME_OVER
            return
        self.current = other_player(self.current)
        if self.vs_ai and self.current == AI:
            self.ai_move_at = pygame.time.get_ticks() + AI_DELAY_MS
        

    # ---------- main loop ----------

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    running = self.handle_click(event.pos)

            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

    def handle_click(self, pos):
        """React to a left click. Returns False to quit the game."""
        if self.state == MENU:
            if self.clicked("2 players", pos):
                self.start(vs_ai=False)
            elif self.clicked("vs AI", pos):
                self.start(vs_ai=True)
            elif self.clicked("Quit", pos):
                return False

        elif self.state == PLAYING:
            ai_turn = self.vs_ai and self.current == AI
            index = pixels_to_cell(*pos)
            if not ai_turn and index is not None and self.board[index] is None:
                self.play(index)

        elif self.state == GAME_OVER:
            if self.clicked("Play again", pos):
                self.start(self.vs_ai)
            elif self.clicked("Menu", pos):
                self.state = MENU
        return True

    def clicked(self, label, pos):
        return label in self.buttons and self.buttons[label].collidepoint(pos)

    def start(self, vs_ai):
        self.vs_ai = vs_ai
        self.reset()
        self.state = PLAYING

    def update(self):
        """Let the AI play once its small delay has passed."""
        if (
            self.state == PLAYING
            and self.ai_move_at is not None
            and pygame.time.get_ticks() >= self.ai_move_at
        ):
            self.ai_move_at = None
            self.play(best_move(self.board, AI))

    # ---------- drawing ----------

    def draw(self):
        self.screen.blit(self.background, (0, 0))
        self.buttons = {}
        if self.state == MENU:
            self.draw_menu()
        else:
            self.draw_board()
            if self.state == PLAYING:
                self.draw_status()
            else:
                self.draw_game_over()

    def draw_text(self, text, font, center, color=WHITE):
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=center)
        self.screen.blit(surface, rect)
        return rect

    def draw_button(self, label, center):
        rect = pygame.Rect(0, 0, 220, 56)
        rect.center = center
        pygame.draw.rect(self.screen, DARK, rect, border_radius=12)
        pygame.draw.rect(self.screen, WHITE, rect, width=2, border_radius=12)
        self.draw_text(label, self.font, center)
        self.buttons[label] = rect

    def draw_menu(self):
        self.draw_text("Tic-Tac-Toe", self.big_font, (WIDTH // 2, 70))
        self.draw_button("2 players", (WIDTH // 2, 170))
        self.draw_button("vs AI", (WIDTH // 2, 245))
        self.draw_button("Quit", (WIDTH // 2, 320))

    def draw_board(self):
        for i in (1, 2):
            pygame.draw.line(self.screen, WHITE, (i * CELL, 0), (i * CELL, 3 * CELL), 3)
            pygame.draw.line(self.screen, WHITE, (0, i * CELL), (WIDTH, i * CELL), 3)
        for index, player in enumerate(self.board):
            if player is not None:
                self.screen.blit(self.pieces[player], cell_to_pixels(index))

    def draw_status(self):
        name = self.names[self.current]
        if self.vs_ai and self.current == AI:
            text = f"{name} (AI) is thinking..."
        else:
            text = f"{name}'s turn"
        self.draw_text(text, self.font, (WIDTH // 2, 3 * CELL + 50))

    def draw_game_over(self):
        # Darken the board so the result stands out
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 140))
        self.screen.blit(shade, (0, 0))

        win = winner(self.board)
        text = f"{self.names[win]} wins!" if win else "Draw!"
        score= f"{self.names['X']} : {self.wins['X']} - {self.wins['O']} : {self.names['O']}"
        self.draw_text(text,self.big_font, (WIDTH // 2, 60), RED if win else WHITE)
        self.draw_text(score,self.font, (WIDTH // 2, 110), WHITE)
        self.draw_button("Play again", (WIDTH // 2, 200))
        self.draw_button("Menu", (WIDTH // 2, 275))
