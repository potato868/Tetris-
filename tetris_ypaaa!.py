import pygame

# 初期化
pygame.init()

# 設定
CELL_SIZE = 30
COLS, ROWS = 10, 20
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
BLACK, GRAY, CYAN = (0, 0, 0), (128, 128, 128), (0, 255, 255)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()
fall_speed = 30
frame_count = 0

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]  # フィールドを作成
block_position = [COLS // 2 * CELL_SIZE, 0]  # 初期位置
block_color = CYAN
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

def draw_block(position, color):
    x, y = position
    for i in range(4):
        rect = pygame.Rect(x, y + i * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, GRAY, rect, 1)

def check_collision():
    y = block_position[1] // CELL_SIZE
    x = block_position[0] // CELL_SIZE
    for i in range(4):
        if y + i + 1 >= ROWS or field[y + i + 1][x] != BLACK:
            return True
    return False

def fix_block():
    global block_fixed
    y = block_position[1] // CELL_SIZE
    x = block_position[0] // CELL_SIZE
    for i in range(4):
        if 0 <= y + i < ROWS:
            field[y + i][x] = block_color
    block_fixed = True

def generate_new_block():
    global block_position, block_fixed, block_color
    block_position = [COLS // 2 * CELL_SIZE, 0]
    block_color = CYAN
    block_fixed = False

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
                new_x = block_position[0] - CELL_SIZE
                if new_x >= 0:
                    x = new_x // CELL_SIZE
                    y = block_position[1] // CELL_SIZE
                    if all(0 <= y + i < ROWS and field[y + i][x] == BLACK for i in range(4)):
                        block_position[0] = new_x
            elif event.key == pygame.K_RIGHT:
                new_x = block_position[0] + CELL_SIZE
                if new_x <= (COLS - 1) * CELL_SIZE:
                    x = new_x // CELL_SIZE
                    y = block_position[1] // CELL_SIZE
                    if all(0 <= y + i < ROWS and field[y + i][x] == BLACK for i in range(4)):
                        block_position[0] = new_x

    # ブロックを落下させる
    frame_count += 1
    if frame_count >= fall_speed:
        if not block_fixed:
            block_position[1] += CELL_SIZE
        frame_count = 0

    # 衝突時に固定して新ブロック生成
    if check_collision():
        fix_block()
        generate_new_block()

    draw_block(block_position, block_color)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
