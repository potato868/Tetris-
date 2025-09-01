import pygame
import random

pygame.init()

# 画面設定
CELL_SIZE = 30
COLS, ROWS = 20, 25
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)

COLORS = [
    (0, 255, 255),   # I - シアン
    (0, 0, 255),     # J - 青
    (255, 165, 0),   # L - オレンジ
    (255, 255, 0),   # O - 黄
    (0, 255, 0),     # S - 緑
    (128, 0, 128),   # T - 紫
    (255, 0, 0),     # Z - 赤
]

BLOCKS = [
    [   # I
        [0,0,0,0],
        [1,1,1,1],
        [0,0,0,0],
        [0,0,0,0],
    ],
    [   # J
        [1,0,0],
        [1,1,1],
        [0,0,0],
    ],
    [   # L
        [0,0,1],
        [1,1,1],
        [0,0,0],
    ],
    [   # O
        [1,1],
        [1,1],
    ],
    [   # S
        [0,1,1],
        [1,1,0],
        [0,0,0],
    ],
    [   # T
        [0,1,0],
        [1,1,1],
        [0,0,0],
    ],
    [   # Z
        [1,1,0],
        [0,1,1],
        [0,0,0],
    ],
]

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("協力テトリス")

clock = pygame.time.Clock()

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]

# プレイヤークラス
class Player:
    def __init__(self, controls):
        self.controls = controls
        self.current_block = None
        self.current_color = None
        self.position = [0, 0]
        self.block_fixed = False
        self.previous_block_idx = -1

    def spawn_new_block(self):
        idx = random.randint(0, len(BLOCKS)-1)
        while idx == self.previous_block_idx:
            idx = random.randint(0, len(BLOCKS)-1)
        self.previous_block_idx = idx
        self.current_block = BLOCKS[idx]
        self.current_color = COLORS[idx]
        self.position = [COLS // 2 - len(self.current_block[0]) // 2, 0]
        self.block_fixed = False

    def rotate_block(self):
        size = len(self.current_block)
        rotated = [[0] * size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                rotated[i][j] = self.current_block[size - j - 1][i]
        if can_move(rotated, self.position[0], self.position[1]):
            self.current_block = rotated

    def move(self, dx, dy):
        nx = self.position[0] + dx
        ny = self.position[1] + dy
        if can_move(self.current_block, nx, ny):
            self.position = [nx, ny]

    def hard_drop(self):
        global lines_cleared_total, running
        px, py = self.position
        while can_move(self.current_block, px, py + 1):
            py += 1
        self.position = [px, py]
        fix_block(self)
        cleared = clear_lines()
        if cleared > 0:
            lines_cleared_total += cleared
        self.spawn_new_block()
        # ゲームオーバー判定
        if not can_move(self.current_block, self.position[0], self.position[1]):
            game_over()
            running = False
        self.block_fixed = False  # 新ブロックは未固定

def can_move(shape, pos_x, pos_y):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                fx = pos_x + x
                fy = pos_y + y
                if fx < 0 or fx >= COLS or fy >= ROWS:
                    return False
                if fy >= 0 and field[fy][fx] != BLACK:
                    return False
    return True

def fix_block(player):
    px, py = player.position
    for y, row in enumerate(player.current_block):
        for x, cell in enumerate(row):
            if cell:
                fx = px + x
                fy = py + y
                if 0 <= fx < COLS and 0 <= fy < ROWS:
                    field[fy][fx] = player.current_color

def clear_lines():
    global field
    new_field = []
    lines_cleared = 0
    for row in field:
        if all(cell != BLACK for cell in row):
            lines_cleared += 1
        else:
            new_field.append(row)
    for _ in range(lines_cleared):
        new_field.insert(0, [BLACK for _ in range(COLS)])
    field = new_field
    return lines_cleared

def draw_grid():
    for x in range(COLS + 1):
        pygame.draw.line(screen, WHITE, (x * CELL_SIZE, 0), (x * CELL_SIZE, SCREEN_HEIGHT))
    for y in range(ROWS + 1):
        pygame.draw.line(screen, WHITE, (0, y * CELL_SIZE), (SCREEN_WIDTH, y * CELL_SIZE))

def draw_field():
    for y in range(ROWS):
        for x in range(COLS):
            if field[y][x] != BLACK:
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, field[y][x], rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

def draw_block(player):
    px, py = player.position
    for y, row in enumerate(player.current_block):
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect((px + x) * CELL_SIZE, (py + y) * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, player.current_color, rect)
                pygame.draw.rect(screen, WHITE, rect, 2)

def game_over():
    font = pygame.font.SysFont(None, 72)
    text = font.render("GAME OVER", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.update()
    pygame.time.wait(3000)

def game_clear():
    font = pygame.font.SysFont(None, 72)
    text = font.render("CLEAR!", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.update()
    pygame.time.wait(3000)

controls_p1 = {
    'left': pygame.K_a,
    'right': pygame.K_d,
    'down': pygame.K_s,
    'rotate': pygame.K_w,
    'hard_drop': pygame.K_z,
}
controls_p2 = {
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT,
    'down': pygame.K_DOWN,
    'rotate': pygame.K_UP,
    'hard_drop': pygame.K_SPACE,
}

player1 = Player(controls_p1)
player2 = Player(controls_p2)
player1.spawn_new_block()
player2.spawn_new_block()

lines_cleared_total = 0
fall_speed = 30
frame_count = 0
running = True

while running:
    screen.fill(BLACK)
    draw_grid()
    draw_field()
    draw_block(player1)
    draw_block(player2)

    font = pygame.font.SysFont(None, 24)
    lines_text = font.render(f"Lines cleared: {lines_cleared_total}/25", True, WHITE)
    screen.blit(lines_text, (5, 5))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # プレイヤー1操作
            if event.key == player1.controls['left']:
                player1.move(-1, 0)
            elif event.key == player1.controls['right']:
                player1.move(1, 0)
            elif event.key == player1.controls['down']:
                player1.move(0, 1)
            elif event.key == player1.controls['rotate']:
                player1.rotate_block()
            elif event.key == player1.controls['hard_drop']:
                player1.hard_drop()
                frame_count = 0  # 連続落下リセット

            # プレイヤー2操作
            if event.key == player2.controls['left']:
                player2.move(-1, 0)
            elif event.key == player2.controls['right']:
                player2.move(1, 0)
            elif event.key == player2.controls['down']:
                player2.move(0, 1)
            elif event.key == player2.controls['rotate']:
                player2.rotate_block()
            elif event.key == player2.controls['hard_drop']:
                player2.hard_drop()
                frame_count = 0

    frame_count += 1
    if frame_count >= fall_speed:
        # プレイヤー1落下
        if not player1.block_fixed:
            if can_move(player1.current_block, player1.position[0], player1.position[1] + 1):
                player1.position[1] += 1
            else:
                fix_block(player1)
                cleared = clear_lines()
                if cleared > 0:
                    lines_cleared_total += cleared
                player1.spawn_new_block()
                if not can_move(player1.current_block, player1.position[0], player1.position[1]):
                    game_over()
                    running = False

        # プレイヤー2落下
        if not player2.block_fixed:
            if can_move(player2.current_block, player2.position[0], player2.position[1] + 1):
                player2.position[1] += 1
            else:
                fix_block(player2)
                cleared = clear_lines()
                if cleared > 0:
                    lines_cleared_total += cleared
                player2.spawn_new_block()
                if not can_move(player2.current_block, player2.position[0], player2.position[1]):
                    game_over()
                    running = False

        frame_count = 0

    # クリア条件
    if lines_cleared_total >= 25:
        game_clear()
        running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()