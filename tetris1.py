import time
import pygame

# 初期化
pygame.init()

# 各マスのサイズ
cell_size = 30  # 1マスのサイズ

# メインエリアのサイズ
cols = 10  # 横のマス数(メインフィールド)
rows = 20  # 縦のマス数(メインフィールド)

# ネクストフィールドのサイズ
next_cols = 10  # 横のマス数(ネクストフィールド)
next_rows = 10  # 縦のマス数(ネクストフィールド)

# ウィンドウのサイズ
screen_width = (cols + next_cols) * cell_size  # メインフィールドとネクストフィールドの幅
screen_height = rows * cell_size  # 高さはメインフィールドと同じ

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tetris")  # ゲーム名を設定

# 色の定義
white = (255, 255, 255)
black = (0, 0, 0)
gray = (128, 128, 128)
cyan = (0, 255, 255)  # Iミノ

# フィールドの状態を保存する2次元配列の初期化
field = [[black for _ in range(cols)] for _ in range(rows)]

# グリッドを描画する関数
def draw_grid():
    for x in range(0, screen_width // 2, cell_size):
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
block_position = [0, 0]
Block_color = cyan
block_fixed = False
clock = pygame.time.Clock()

# 初期ブロックの色
Block_color = cyan
next_block_color = cyan  # **この部分をグローバル定義！**

# 新しいブロックを生成する関数
def generate_new_block():
    global block_position, block_fixed, Block_color, next_block_color
    block_position = [cols // 2 * cell_size, 0]  # 新しいブロックの初期位置（中央の上部）
    Block_color = next_block_color  # 次のブロックの色を現在のブロックとして使用

 # ここで次のブロックの色を更新（ランダム化も可能）
    next_block_color = cyan  # 例えばランダムに変更するなら、別の色に変更できる

    block_fixed = False  # 固定状態をリセット

def check_and_clear_lines(): # 行が埋まっているかどうかをチェックして削除する関数
    global field
    new_field = [row for row in field if any(color == black for color in row)]  # 黒いセルがある行だけを残す
    lines_cleared = rows - len(new_field)  # 削除された行数を計算
    
    # 削除された行数分、上から空行を追加
    for _ in range(lines_cleared):
        new_field.insert(0, [black for _ in range(cols)])  
    
    field = new_field  # フィールドを更新

    next_block_color = cyan  # 次のブロックの色（今後ランダム化可能）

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

    if block_position[1] + 4 * cell_size >= rows * cell_size:
        block_fixed = True

        # ブロックをフィールドに保存（範囲チェックを追加）
        for i in range(4):
            new_y = (block_position[1] // cell_size) + i
            if new_y < rows:  # フィールドの範囲を超えないようチェック
                field[new_y][block_position[0] // cell_size] = Block_color

    # **ライン削除を実行**
    check_and_clear_lines()

    # **ブロックを固定後、新しいブロックを生成**

    # フレームカウントを利用して落下速度を調整
    frame_count += 1
    if frame_count >= fall_speed: #一定フレーム数ごとにブロックを落とす
        if not block_fixed:
            block_position[1] += cell_size
            if block_position[1] + 4 * cell_size >= rows * cell_size:
                block_fixed = True

                # ブロックをフィールドに記録
                for i in range(4):
                    new_y = (block_position[1] // cell_size) + i
                    if new_y < rows:  # フィールドの範囲を超えないようチェック
                        field[new_y][block_position[0] // cell_size] = Block_color
               
                check_and_clear_lines()  # 固定後、ライン削除のチェック
                generate_new_block()  # **新しいブロックを生成**

        frame_count = 0

    draw_grid()
    draw_I_block(block_position, Block_color)
    pygame.display.update()

    clock.tick(60)

pygame.quit()