import pygame
import random

# 初期化
pygame.init()

# 設定
CELL_SIZE = 30
COLS, ROWS = 10, 20
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
BLACK, GRAY = (0, 0, 0), (128, 128, 128)

# ブロックの形状（基準点からの相対座標）
SHAPES = {
    'I': [(0,0), (0,1), (0,2), (0,3)],
    'O': [(0,0), (1,0), (0,1), (1,1)],
    'T': [(0,0), (-1,1), (0,1), (1,1)],
    'S': [(0,0), (1,0), (0,1), (-1,1)],
    'Z': [(0,0), (-1,0), (0,1), (1,1)],
    'J': [(0,0), (0,1), (0,2), (-1,2)],
    'L': [(0,0), (0,1), (0,2), (1,2)],
}

COLORS = {
    'I': (0, 255, 255),    # シアン
    'O': (255, 255, 0),    # 黄色
    'T': (128, 0, 128),    # 紫
    'S': (0, 255, 0),      # 緑
    'Z': (255, 0, 0),      # 赤
    'J': (0, 0, 255),      # 青
    'L': (255, 165, 0),    # オレンジ
}

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()
fall_speed = 30
frame_count = 0

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]  # フィールド

block_position = [COLS // 2 * CELL_SIZE, 0]  # 基準点位置
current_shape = None
block_color = None
block_fixed = False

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

def draw_block(position, shape, color):
    x, y = position
    for dx, dy in SHAPES[shape]:
        px = x + dx * CELL_SIZE
        py = y + dy * CELL_SIZE
        rect = pygame.Rect(px, py, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, GRAY, rect, 1)

def check_collision(pos=None, shape=None):
    if pos is None:
        pos = block_position
    if shape is None:
        shape = current_shape

    x = pos[0] // CELL_SIZE
    y = pos[1] // CELL_SIZE

    for dx, dy in SHAPES[shape]:
        nx, ny = x + dx, y + dy
        if ny >= ROWS or nx < 0 or nx >= COLS:
            return True
        if ny >= 0 and field[ny][nx] != BLACK:
            return True
    return False

def fix_block():
    global block_fixed
    x = block_position[0] // CELL_SIZE
    y = block_position[1] // CELL_SIZE
    for dx, dy in SHAPES[current_shape]:
        nx, ny = x + dx, y + dy
        if 0 <= ny < ROWS and 0 <= nx < COLS:
            field[ny][nx] = block_color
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
    global block_position, block_fixed, block_color, current_shape
    current_shape = random.choice(list(SHAPES.keys()))
    block_color = COLORS[current_shape]
    block_position = [COLS // 2 * CELL_SIZE, 0]
    block_fixed = False

def move_block(dx, dy):
    new_pos = [block_position[0] + dx * CELL_SIZE, block_position[1] + dy * CELL_SIZE]
    if not check_collision(new_pos, current_shape):
        return new_pos
    return block_position

def hard_drop():
    global block_position
    while True:
        new_pos = [block_position[0], block_position[1] + CELL_SIZE]
        if check_collision(new_pos, current_shape):
            break
        block_position = new_pos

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
            if event.key == pygame.K_LEFT:
                block_position = move_block(-1, 0)
            elif event.key == pygame.K_RIGHT:
                block_position = move_block(1, 0)
            elif event.key == pygame.K_DOWN:
                hard_drop()

    # 自動落下
    frame_count += 1
    if frame_count >= fall_speed:
        if not block_fixed:
            new_pos = [block_position[0], block_position[1] + CELL_SIZE]
            if check_collision(new_pos, current_shape):
                fix_block()
                clear_lines()
                generate_new_block()
            else:
                block_position = new_pos
        frame_count = 0

    # 衝突判定（ブロックが落下した直後など）
    if block_fixed:
        generate_new_block()

    draw_block(block_position, current_shape, block_color)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
