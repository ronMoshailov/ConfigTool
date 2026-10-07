import random
import pygame


# ============================================================
# Configuration
# ============================================================

COLS = 10
ROWS = 20
CELL_SIZE = 30

BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

SIDE_PANEL_WIDTH = 180

WINDOW_WIDTH = BOARD_WIDTH + SIDE_PANEL_WIDTH
WINDOW_HEIGHT = BOARD_HEIGHT

FPS = 60

# Time between automatic downward movements
INITIAL_FALL_SPEED = 500  # milliseconds


# ============================================================
# Colors
# ============================================================

BLACK = (15, 15, 20)
DARK_GRAY = (30, 30, 35)
GRAY = (70, 70, 75)
WHITE = (240, 240, 240)

CYAN = (0, 220, 220)
YELLOW = (240, 220, 0)
PURPLE = (160, 70, 220)
GREEN = (0, 200, 80)
RED = (220, 50, 50)
BLUE = (50, 100, 220)
ORANGE = (240, 140, 20)


# ============================================================
# Tetrominoes
# ============================================================

SHAPES = [
    (
        [
            [1, 1, 1, 1]
        ],
        CYAN
    ),

    (
        [
            [1, 1],
            [1, 1]
        ],
        YELLOW
    ),

    (
        [
            [0, 1, 0],
            [1, 1, 1]
        ],
        PURPLE
    ),

    (
        [
            [1, 0, 0],
            [1, 1, 1]
        ],
        BLUE
    ),

    (
        [
            [0, 0, 1],
            [1, 1, 1]
        ],
        ORANGE
    ),

    (
        [
            [0, 1, 1],
            [1, 1, 0]
        ],
        GREEN
    ),

    (
        [
            [1, 1, 0],
            [0, 1, 1]
        ],
        RED
    )
]


# ============================================================
# Piece
# ============================================================

class Piece:

    def __init__(self):
        shape, color = random.choice(SHAPES)

        # Copy the matrix so rotations don't modify SHAPES
        self.shape = [row[:] for row in shape]
        self.color = color

        self.x = COLS // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        """
        Rotate the piece 90 degrees clockwise.
        """
        self.shape = [
            list(row)
            for row in zip(*self.shape[::-1])
        ]


# ============================================================
# Game
# ============================================================

class Tetris:

    def __init__(self):

        self.board = [
            [None for _ in range(COLS)]
            for _ in range(ROWS)
        ]

        self.current_piece = Piece()
        self.next_piece = Piece()

        self.score = 0
        self.lines = 0
        self.level = 1

        self.fall_speed = INITIAL_FALL_SPEED
        self.last_fall_time = pygame.time.get_ticks()

        self.game_over = False

    # --------------------------------------------------------
    # Collision
    # --------------------------------------------------------

    def collision(self, piece, dx=0, dy=0):

        for row in range(len(piece.shape)):
            for col in range(len(piece.shape[row])):

                if piece.shape[row][col] == 0:
                    continue

                new_x = piece.x + col + dx
                new_y = piece.y + row + dy

                # Left / right walls
                if new_x < 0 or new_x >= COLS:
                    return True

                # Floor
                if new_y >= ROWS:
                    return True

                # Existing block
                if new_y >= 0 and self.board[new_y][new_x] is not None:
                    return True

        return False

    # --------------------------------------------------------
    # Move piece
    # --------------------------------------------------------

    def move(self, dx, dy):

        if not self.collision(self.current_piece, dx, dy):

            self.current_piece.x += dx
            self.current_piece.y += dy

            return True

        return False

    # --------------------------------------------------------
    # Rotate piece
    # --------------------------------------------------------

    def rotate(self):

        old_shape = [row[:] for row in self.current_piece.shape]

        self.current_piece.rotate()

        # If rotation causes collision, undo it
        if self.collision(self.current_piece):

            self.current_piece.shape = old_shape

    # --------------------------------------------------------
    # Lock piece
    # --------------------------------------------------------

    def lock_piece(self):

        piece = self.current_piece

        for row in range(len(piece.shape)):
            for col in range(len(piece.shape[row])):

                if piece.shape[row][col] == 0:
                    continue

                board_x = piece.x + col
                board_y = piece.y + row

                if board_y < 0:
                    self.game_over = True
                    return

                self.board[board_y][board_x] = piece.color

        self.clear_lines()

        # Move next piece to current
        self.current_piece = self.next_piece
        self.next_piece = Piece()

        # Check whether the new piece immediately collides
        if self.collision(self.current_piece):
            self.game_over = True

    # --------------------------------------------------------
    # Clear completed lines
    # --------------------------------------------------------

    def clear_lines(self):

        new_board = []

        cleared = 0

        for row in self.board:

            if all(cell is not None for cell in row):
                cleared += 1
            else:
                new_board.append(row)

        # Add empty rows at the top
        while len(new_board) < ROWS:
            new_board.insert(0, [None] * COLS)

        self.board = new_board

        if cleared > 0:

            self.lines += cleared

            # Classic-ish scoring
            score_table = {
                1: 100,
                2: 300,
                3: 500,
                4: 800
            }

            self.score += score_table.get(cleared, 0) * self.level

            # Increase level every 10 lines
            self.level = self.lines // 10 + 1

            # Make pieces fall faster
            self.fall_speed = max(
                80,
                INITIAL_FALL_SPEED - (self.level - 1) * 40
            )

    # --------------------------------------------------------
    # Automatic falling
    # --------------------------------------------------------

    def update(self):

        current_time = pygame.time.get_ticks()

        if current_time - self.last_fall_time >= self.fall_speed:

            if not self.move(0, 1):
                self.lock_piece()

            self.last_fall_time = current_time

    # --------------------------------------------------------
    # Hard drop
    # --------------------------------------------------------

    def hard_drop(self):

        while self.move(0, 1):
            pass

        self.lock_piece()

    # --------------------------------------------------------
    # Reset
    # --------------------------------------------------------

    def reset(self):

        self.__init__()


# ============================================================
# Drawing
# ============================================================

def draw_block(screen, x, y, color):

    rect = pygame.Rect(
        x * CELL_SIZE,
        y * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE
    )

    pygame.draw.rect(screen, color, rect)

    # Highlight
    pygame.draw.rect(
        screen,
        WHITE,
        rect,
        1
    )


def draw_board(screen, game):

    # Background
    pygame.draw.rect(
        screen,
        BLACK,
        (0, 0, BOARD_WIDTH, BOARD_HEIGHT)
    )

    # Grid
    for row in range(ROWS):
        for col in range(COLS):

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(
                screen,
                DARK_GRAY,
                rect,
                1
            )

    # Existing blocks
    for row in range(ROWS):
        for col in range(COLS):

            color = game.board[row][col]

            if color is not None:
                draw_block(screen, col, row, color)

    # Current piece
    piece = game.current_piece

    for row in range(len(piece.shape)):
        for col in range(len(piece.shape[row])):

            if piece.shape[row][col]:

                x = piece.x + col
                y = piece.y + row

                if y >= 0:
                    draw_block(
                        screen,
                        x,
                        y,
                        piece.color
                    )


def draw_next_piece(screen, game, font):

    panel_x = BOARD_WIDTH + 20

    text = font.render(
        "NEXT",
        True,
        WHITE
    )

    screen.blit(
        text,
        (panel_x, 30)
    )

    piece = game.next_piece

    preview_cell = 25

    for row in range(len(piece.shape)):
        for col in range(len(piece.shape[row])):

            if piece.shape[row][col]:

                rect = pygame.Rect(
                    panel_x + col * preview_cell,
                    70 + row * preview_cell,
                    preview_cell,
                    preview_cell
                )

                pygame.draw.rect(
                    screen,
                    piece.color,
                    rect
                )

                pygame.draw.rect(
                    screen,
                    WHITE,
                    rect,
                    1
                )


def draw_info(screen, game, font):

    panel_x = BOARD_WIDTH + 20

    score_text = font.render(
        f"Score: {game.score}",
        True,
        WHITE
    )

    lines_text = font.render(
        f"Lines: {game.lines}",
        True,
        WHITE
    )

    level_text = font.render(
        f"Level: {game.level}",
        True,
        WHITE
    )

    screen.blit(score_text, (panel_x, 180))
    screen.blit(lines_text, (panel_x, 220))
    screen.blit(level_text, (panel_x, 260))


def draw_controls(screen, font):

    panel_x = BOARD_WIDTH + 20

    controls = [
        "CONTROLS",
        "",
        "← →  Move",
        "↓     Soft drop",
        "↑     Rotate",
        "SPACE Hard drop",
        "",
        "R     Restart"
    ]

    y = 330

    for line in controls:

        text = font.render(
            line,
            True,
            WHITE
        )

        screen.blit(
            text,
            (panel_x, y)
        )

        y += 25


def draw_game_over(screen, big_font, font):

    # Dark transparent-ish overlay
    overlay = pygame.Surface(
        (BOARD_WIDTH, BOARD_HEIGHT)
    )

    overlay.set_alpha(190)
    overlay.fill(BLACK)

    screen.blit(overlay, (0, 0))

    text = big_font.render(
        "GAME OVER",
        True,
        RED
    )

    restart = font.render(
        "Press R to restart",
        True,
        WHITE
    )

    screen.blit(
        text,
        (
            BOARD_WIDTH // 2 - text.get_width() // 2,
            BOARD_HEIGHT // 2 - 40
        )
    )

    screen.blit(
        restart,
        (
            BOARD_WIDTH // 2 - restart.get_width() // 2,
            BOARD_HEIGHT // 2 + 20
        )
    )


# ============================================================
# Main
# ============================================================

def main():

    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    pygame.display.set_caption("Python Tetris")

    clock = pygame.time.Clock()

    font = pygame.font.SysFont(
        "Arial",
        20
    )

    big_font = pygame.font.SysFont(
        "Arial",
        36,
        bold=True
    )

    game = Tetris()

    running = True

    while running:

        # ----------------------------------------------------
        # Events
        # ----------------------------------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    game.reset()

                if not game.game_over:

                    if event.key == pygame.K_LEFT:
                        game.move(-1, 0)

                    elif event.key == pygame.K_RIGHT:
                        game.move(1, 0)

                    elif event.key == pygame.K_DOWN:
                        game.move(0, 1)

                    elif event.key == pygame.K_UP:
                        game.rotate()

                    elif event.key == pygame.K_SPACE:
                        game.hard_drop()

        # ----------------------------------------------------
        # Update
        # ----------------------------------------------------

        if not game.game_over:
            game.update()

        # ----------------------------------------------------
        # Draw
        # ----------------------------------------------------

        screen.fill(DARK_GRAY)

        draw_board(screen, game)
        draw_next_piece(screen, game, font)
        draw_info(screen, game, font)
        draw_controls(screen, font)

        if game.game_over:
            draw_game_over(
                screen,
                big_font,
                font
            )

        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()