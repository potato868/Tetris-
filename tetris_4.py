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

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]
clock = pygame.time.Clock()
fall_speed = 30
frame_count = 0
block_fixed = False
block_position = [COLS // 2 * CELL_SIZE, 0]
block_color = CYAN

def draw_grid():
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.rect(screen, GRAY, pygame.Rect(x, y, CELL_SIZE, CELL_SIZE), 1)

def draw_block(position, color):
    x, y = position
    for i in range(4):
        rect = pygame.Rect(x, y + i * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, GRAY, rect, 1)

def check_collision():
    return block_position[1] + 4 * CELL_SIZE >= ROWS * CELL_SIZE

def fix_block():
    global block_fixed
    block_fixed = True
    for i in range(4):
        y = (block_position[1] // CELL_SIZE) + i
        if 0 <= y < ROWS:
            field[y][block_position[0] // CELL_SIZE] = block_color

def clear_lines():
    global field
    field = [row for row in field if BLACK in row]
    while len(field) < ROWS:
        field.insert(0, [BLACK for _ in range(COLS)])

running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not block_fixed and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                new_x = block_position[0] - CELL_SIZE
                if new_x >= 0:
                    block_position[0] = new_x
            elif event.key == pygame.K_RIGHT:
                new_x = block_position[0] + CELL_SIZE
                if new_x <= (COLS - 1) * CELL_SIZE:
                    block_position[0] = new_x
            elif event.key == pygame.K_DOWN:
                block_position[1] += CELL_SIZE

    frame_count += 1
    if frame_count >= fall_speed:
        if not block_fixed:
            block_position[1] += CELL_SIZE
        frame_count = 0

    if check_collision():
        fix_block()
        clear_lines()
        block_position = [COLS // 2 * CELL_SIZE, 0]
        block_fixed = False
        block_color = CYAN

    draw_grid()
    draw_block(block_position, block_color)
    pygame.display.update()
    clock.tick(60)

pygame.quit()