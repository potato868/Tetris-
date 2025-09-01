import time
import pygame

# 初期化
pygame.init()

# 各マスのサイズ
cell_size = 30  # 1マスのサイズ

# メインエリアのサイズ
cols = 10  # 横のマス数(メインフィールド)
rows = 20  # 縦のマス数(メインフィールド)

# ウィンドウのサイズ
screen_width = cols * cell_size
screen_height = rows * cell_size

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tetris")  # ゲーム名を設定

# 色の定義
black = (0, 0, 0)
gray = (128, 128, 128)
cyan = (0, 255, 255)  # Iミノ

# フィールドの状態を保存する2次元配列の初期化
field = [[black for _ in range(cols)] for _ in range(rows)]

# グリッドを描画する関数
def draw_grid():
    for x in range(0, screen_width, cell_size):
        for y in range(0, screen_height, cell_size):
            rect = pygame.Rect(x, y, cell_size, cell_size)
            pygame.draw.rect(screen, gray, rect, 1)

# I型ブロックを描画する関数
def draw_I_block(position, color):
    block_x, block_y = position
    for i in range(4):
        rect = pygame.Rect(block_x, block_y + i * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, gray, rect, 1)

# ブロックの落下速度調整
fall_speed = 30
frame_count = 0

running = True
block_position = [cols // 2 * cell_size, 0]  # 初期位置（中央）
Block_color = cyan
block_fixed = False
next_block_color = cyan
clock = pygame.time.Clock()

# 新しいブロックを生成する関数
def generate_new_block():
    global block_position, block_fixed, Block_color, next_block_color
    block_position = [cols // 2 * cell_size, 0]  # 新しいブロックの初期位置（中央）
    Block_color = next_block_color  # 次のブロックの色を現在のブロックとして使用
    next_block_color = cyan  # 次のブロックの色（ランダム化可能）
    block_fixed = False  # 固定状態をリセット

# 行が埋まっているかどうかをチェックして削除する関数
def check_and_clear_lines():
    global field
    new_field = [row for row in field if any(color == black for color in row)]
    lines_cleared = rows - len(new_field)  # 削除された行数を計算

    # 削除された行数分、上から空行を追加
    for _ in range(lines_cleared):
        new_field.insert(0, [black for _ in range(cols)])  
    
    field = new_field  # フィールドを更新

while running:
    screen.fill(black)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not block_fixed and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                block_position[0] -= cell_size
                block_position[0] = max(block_position[0], 0)
            elif event.key == pygame.K_RIGHT:
                block_position[0] += cell_size
                block_position[0] = min(block_position[0], (cols - 1) * cell_size)
            elif event.key == pygame.K_DOWN:
                block_position[1] += cell_size

    # フレームカウントを利用して落下速度を調整
    frame_count += 1
    if frame_count >= fall_speed:  # 一定フレーム数ごとにブロックを落とす
        if not block_fixed:
            block_position[1] += cell_size
        frame_count = 0

    # **ブロックがフィールドの底についたら固定**
    if block_position[1] + 4 * cell_size >= rows * cell_size:
        block_fixed = True

        # **フィールドにブロックを保存（範囲チェックを追加）**
        for i in range(4):
            new_y = (block_position[1] // cell_size) + i
            if 0 <= new_y < rows:  # **範囲外アクセスを防ぐ**
                field[new_y][block_position[0] // cell_size] = Block_color

        # **ライン削除を実行**
        check_and_clear_lines()

        # **新しいブロックを生成**
        generate_new_block()

    draw_grid()
    draw_I_block(block_position, Block_color)
    pygame.display.update()

    clock.tick(60)

pygame.quit()