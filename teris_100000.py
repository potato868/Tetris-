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
fall_speed = 30  # 落下速度（フレーム数）
frame_count = 0

# フィールド（ROWS x COLS）の初期化（すべて BLACK ＝空セル）
field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]

# ブロック情報（今回は縦4マスの1種類のみ）
block_position = [COLS // 2 * CELL_SIZE, 0]  # ブロックの左上座標
block_color = CYAN
block_fixed = False  # 固定済みかどうか

def draw_grid():
    """背景にグリッドを描画"""
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
            pygame.draw.rect(screen, GRAY, pygame.Rect(x, y, CELL_SIZE, CELL_SIZE), 1)

def draw_field():
    """フィールド上に固定されたブロックを描画"""
    for y in range(ROWS):
        for x in range(COLS):
            if field[y][x] != BLACK:
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, field[y][x], rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

def draw_block(position, color):
    """縦4マスのブロックを描画"""
    x, y = position
    for i in range(4):
        rect = pygame.Rect(x, y + i * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, GRAY, rect, 1)

def check_collision_offset(dx, dy):
    """
    ブロックを dx, dy だけ移動させた場合に衝突するかチェック
    衝突の条件：
      - 移動後、フィールド外に出る
      - 移動後の各セルが既に固定されたブロックと重なる
    """
    y = block_position[1] // CELL_SIZE
    x = block_position[0] // CELL_SIZE

    for i in range(4):
        new_y = y + i + dy
        new_x = x + dx

        # フィールド外のチェック（上下左右）
        if new_x < 0 or new_x >= COLS or new_y < 0 or new_y >= ROWS:
            return True

        # 既存ブロックとの衝突チェック
        if field[new_y][new_x] != BLACK:
            return True
    return False

def check_collision_down():
    """
    ブロックが下に落下する場合の衝突判定。
    下方向 (dy = 1) のオフセットでチェックする。
    """
    return check_collision_offset(0, 1)

def fix_block():
    """
    現在のブロック位置のセルをフィールドへ固定する
    （衝突があった際に背景となるフィールドにブロック色を記録）
    """
    global block_fixed
    y = block_position[1] // CELL_SIZE
    x = block_position[0] // CELL_SIZE
    for i in range(4):
        if y + i < ROWS:
            field[y + i][x] = block_color
    block_fixed = True

def generate_new_block():
    """新しいブロックを生成（初期位置・色設定）"""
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
            # 左右移動は check_collision_offset を使って、境界・固定ブロックとの衝突をチェック
            if event.key == pygame.K_LEFT:
                if not check_collision_offset(-1, 0):
                    block_position[0] -= CELL_SIZE
            elif event.key == pygame.K_RIGHT:
                if not check_collision_offset(1, 0):
                    block_position[0] += CELL_SIZE

    # 落下処理（一定フレームごとに下方向へ移動）
    frame_count += 1
    if frame_count >= fall_speed:
        if not block_fixed:
            # 下に衝突していなければ下へ移動
            if not check_collision_down():
                block_position[1] += CELL_SIZE
            else:
                # 衝突している場合はブロックを固定し、新しいブロックを生成
                fix_block()
                generate_new_block()2
        frame_count = 0

    draw_block(block_position, block_color)
    pygame.display.update()
    clock.tick(60)

pygame.quit()