import pygame

# 初期化
pygame.init()

# 設定
CELL_SIZE = 30
COLS, ROWS = 10, 20
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
BLACK, GRAY = (0, 0, 0), (128, 128, 128)
COLORS = [
    (0, 255, 255),   # シアン (I)
    (0, 0, 255),     # 青 (J)
    (255, 165, 0),   # オレンジ (L)
    (255, 255, 0),   # 黄 (O)
    (0, 255, 0),     # 緑 (S)
    (128, 0, 128),   # 紫 (T)
    (255, 0, 0),     # 赤 (Z)
]

# ブロックの形（4x4マトリクスで表現、1がブロック部分）
BLOCKS = [
    # I
    [
        [0,0,0,0],
        [1,1,1,1],
        [0,0,0,0],
        [0,0,0,0],
    ],
    # J
    [
        [1,0,0],
        [1,1,1],
        [0,0,0],
    ],
    # L
    [
        [0,0,1],
        [1,1,1],
        [0,0,0],
    ],
    # O
    [
        [1,1],
        [1,1],
    ],
    # S
    [
        [0,1,1],
        [1,1,0],
        [0,0,0],
    ],
    # T
    [
        [0,1,0],
        [1,1,1],
        [0,0,0],
    ],
    # Z
    [
        [1,1,0],
        [0,1,1],
        [0,0,0],
    ],
]

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()
fall_speed = 30
frame_count = 0

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]

# ブロックの状態（形、色、位置）
current_block = None
current_color = None
block_position = [0, 0]
block_fixed = False

import random

def draw_grid():
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.rect(screen, GRAY, pygame.Rect(x, y, CELL_SIZE, CELL_SIZE), 1)

def draw_field():
    for y in range(ROWS):
        for x in range(COLS):
            if field[y][x] != BLACK:
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, field[y][x], rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

def draw_block(shape, position, color):
    px, py = position
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect(px + x * CELL_SIZE, py + y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

def rotate_clockwise(shape):
    # shapeは2Dリスト(4x4または3x3など)
    # 時計回り90度回転を返す
    size = len(shape)
    return [[shape[size - j - 1][i] for j in range(size)] for i in range(size)]

def can_move(shape, pos_x, pos_y):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                field_x = pos_x + x
                field_y = pos_y + y
                if field_x < 0 or field_x >= COLS or field_y >= ROWS:
                    return False
                if field_y >= 0 and field[field_y][field_x] != BLACK:
                    return False
    return True

def fix_block():
    global block_fixed
    px, py = block_position
    px //= CELL_SIZE
    py //= CELL_SIZE
    for y, row in enumerate(current_block):
        for x, cell in enumerate(row):
            if cell:
                if 0 <= py + y < ROWS and 0 <= px + x < COLS:
                    field[py + y][px + x] = current_color
    block_fixed = True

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

def generate_new_block():
    global current_block, current_color, block_position, block_fixed
    idx = random.randint(0, len(BLOCKS) - 1)
    current_block = BLOCKS[idx]
    current_color = COLORS[idx]
    block_position = [ (COLS // 2 - len(current_block[0]) // 2) * CELL_SIZE, 0]
    block_fixed = False

def check_collision():
    px, py = block_position
    px //= CELL_SIZE
    py //= CELL_SIZE
    return not can_move(current_block, px, py + 1)

def hard_drop():
    global block_position
    px, py = block_position
    px //= CELL_SIZE
    py //= CELL_SIZE
    while can_move(current_block, px, py + 1):
        py += 1
    block_position = [px * CELL_SIZE, py * CELL_SIZE]

# 初期ブロック生成
generate_new_block()

running = True
while running:
    screen.fill(BLACK)
    draw_grid()
    draw_field()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not block_fixed and event.type == pygame.KEYDOWN:
            px, py = block_position
            px //= CELL_SIZE
            py //= CELL_SIZE

            if event.key == pygame.K_LEFT:
                if can_move(current_block, px - 1, py):
                    block_position[0] -= CELL_SIZE
            elif event.key == pygame.K_RIGHT:
                if can_move(current_block, px + 1, py):
                    block_position[0] += CELL_SIZE
            elif event.key == pygame.K_DOWN:
                hard_drop()
            elif event.key == pygame.K_UP:
                rotated = rotate_clockwise(current_block)
                if can_move(rotated, px, py):
                    current_block = rotated

    frame_count += 1
    if frame_count >= fall_speed:
        if not block_fixed:
            px, py = block_position
            px //= CELL_SIZE
            py //= CELL_SIZE
            if can_move(current_block, px, py + 1):
                block_position[1] += CELL_SIZE
            else:
                fix_block()
                clear_lines()
                generate_new_block()
        frame_count = 0

    # 衝突していたら固定して新しいブロック生成
    if block_fixed:
        fix_block()
        clear_lines()
        generate_new_block()

    draw_block(current_block, block_position, current_color)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
