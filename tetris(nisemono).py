import time
import pygame

#初期化
pygame.init()

#各マスのサイズ
cell_size = 30  #1マスのサイズ

#メインエリアのサイズ
cols = 10 #横のマス数(メインフィールド)cols:列
rows = 20 #縦のマス数(メインフィールド)rows:行

#ネクストフィールドのサイズ
next_cols = 10 #横のマス数(ネクストフィールド)　
next_rows = 10 #縦のマス数(ネクストフィールド)　

#ネクストフィールドに次のブロック(I型)を表示する関数
def draw_next_block():
    #ネクストフィールドの開始位置
    start_x = cols * cell_size + cell_size #ネクストフィールドの中央に表示
    start_y = cell_size #上部から少し下に表示

    #I型ブロックをネクストフィールドに描画
    for i in range(4):
        rect = pygame.Rect(start_x, start_y + i * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, cyan, rect)
        pygame.draw.rect(screen, gray, rect, 1) #枠線を描画

#ウィンドウのサイズ
screen_width = (cols +next_cols) * cell_size #メインフィールドとネクストフィールドの幅
screen_height = rows * cell_size #高さはメインフィールドと同じ

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tetris")#"Tetris"というゲーム名を設定。

#色の定義
white = (255, 255, 255) 
black = (0, 0, 0)       
gray = (128, 128, 128)
cyan = (0, 255, 255)   #Iミノ
blue = (0, 0, 255)     #Jミノ
orange = (255,165,0)   #Lミノ
yellow = (255,255,0)   #Oミノ
green = (0, 255, 0)    #Sミノ
purple = (128,0,128)   #Tミノ
red = (255,0,0)        #Zミノ

#フィールドの状態を保存する2次元配列の初期化
field = [[black for _ in range(cols)] for _ in range(rows)]
'''
field = []
for _ in range(rows):
    row = []
    for _ in ranger(cols):
        row.append(black)   #黒色
    field.append(row)
'''
#グリッドを描画する関数(メインフィールド用)
def draw_I_block(position, color):
    block_x,block_y = position

    #I型ブロックのセルを描画
    for i in range(4):
        rect = pygame.Rect(block_x,block_y + i * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, gray, rect, 1) #枠線の描画
    
    #ネクストフィールドに次のブロック(I型)を表示する関数
def draw_next_block():
    #ネクストフィールドの開始位置
    start_x = cols * cell_size + cell_size #ネクストフィールドの中央に表示
    start_y = cell_size #上部から少し下に表示

#グリッドを描画する関数
def draw_grid():
    #メインフィールドのグリッドを描画
    for x in range(0, screen_width // 2, cell_size):
        for y in range(0, screen_height, cell_size):
            rect = pygame.Rect(x, y, cell_size, cell_size)
            pygame.draw.rect(screen, gray, rect, 1)
    #ネクストフィールド庸のグリッドを描画する関数
def draw_next_grid():
    start_x = cols * cell_size #メインフィールドの右側からスタート
    for x in range(start_x, screen_width, cell_size):#range:範囲
        for y in range(0, next_rows * cell_size , cell_size):
            rect = pygame.Rect(x, y, cell_size,cell_size)
            pygame.draw.rect(screen, gray, rect, 1)
#ネクストフィールドに次のブロック(I型)を表示する関数
def draw_next_block():
    #ネクストフィールドの開始位置
    start_x = 15 * cell_size #cols * cell_size + cell_size #ネクストフィールドの中央に表示
    start_y = cell_size #上部から少し下に表示

    #I型ブロックをネクストフィールドに描画
    for i in range(4):
        rect = pygame.Rect(start_x, start_y + i * cell_size, cell_size, cell_size)
        pygame.draw.rect(screen, cyan, rect)
        pygame.draw.rect(screen, gray, rect, 1) #枠線を描画

#行が埋まっているかどうかをチェックして削除する
def check_and_clear_lines():
    global field
    new_field = [row for row in field if any(color == black for color in row)]
    #黒の部分が残っている行だけを残す
    lines_cleared = rows - len(new_field)#削除された行数を計算
    for _ in range(lines_cleared): #削除された行数分、上から空行を追加
        new_field.insert(0, [black for _ in range(cols)])
    field = new_field #フィールドを更新
#メイングループ内にI型ブロックの描画を追加
running = True
block_position = [0, 0] #初期位置(左上)
Block_color = cyan #I型ブロックの色
block_fixed = False #ブロックが固定されているかどうか
next_block_color = cyan

clock = pygame.time.Clock()  # フレームレート制御用


#メインループ
running = True
while running:
    screen.fill(black) #背景を黒に塗りつぶす
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #ブロックが固定された場合のみキー入力を処理
        if not block_fixed and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                #左矢印キーでブロックを左に移動
                block_position[0] -= cell_size
                #フィールドの左端に到達しないように制御
                if block_position[0] < 0:
                    block_position[0] = 0
            elif event.key == pygame.K_RIGHT:
                #右矢印キーで右に移動
                block_position[0] += cell_size
                #フィールドの右端に到達しないように制御
                if block_position[0] + cell_size > cols * cell_size:
                    block_position[0] + (cols - 1) * cell_size
            elif event.key == pygame.K_DOWN:
                #下矢印キーでブロックを早く下に移動
                block_position[1] += cell_size
                    
    #I型ブロックを描画
    #draw_I_block([0,0], cyan)

    #画面を更新
    #pygame.display.update()
    #メインフィールドのグリッドを描画
    for i in range(rows):
        for j in range(cols):
            pygame.draw.rect(screen, field[i][j], (j * cell_size, i * cell_size, cell_size, cell_size))

    #メインフィールドのグリッドを描画
    draw_grid()
    #ネクストフィールドのグリッドを描画
    draw_next_grid()
    #外枠を描画
    #メインフィールドの外枠
    #ネクストフィールドの外枠
    #I型ブロックを描画
    draw_I_block(block_position, Block_color)
    #次のブロック(I型)をネクストフィールドに描画
    draw_next_block()
   

    #ブロックを下に移動:
    if not block_fixed:
        block_position[1] += cell_size
        #ブロックが底に到達したかどうかをチェック
        if block_position[1] + 4 * cell_size >= rows * cell_size :
            block_fixed = True
            
            #現在のブロックが固定されたので、フィールドに記録
            for i in range(4):
                print("y"+str(i)+":"+str(block_position[1])+":"+str(block_position[1] // cell_size+i))
                print("x:"+str(i)+":"+str((block_position[0] // cell_size)))
                field[(block_position[1] // cell_size) +i][block_position[0] // cell_size] = Block_color

                check_and_clear_lines() #ブロックが固定された後、ラインの削除をチェック
            #新しいブロックを生成
            block_position = [0, 0]
            block_fixed = False          
            #現在のブロックが固定されたので、次のブロックをメインフィールドに移動
            block_position, block_color = [0, 0], next_block_color
            #新しい次のブロックをネクストフィールドに移動
            next_block_color = cyan #次のブロックをランダムに生成できるよう拡張可能

    #画面を更新
    pygame.display.update()

    #0，3秒待機
    clock.tick(60)
pygame.quit()