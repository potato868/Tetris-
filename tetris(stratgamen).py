import pygame
import random

pygame.init()

# 基本設定
CELL_SIZE = 30
COLS, ROWS = 20, 25
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)

# ...COLORS, BLOCKS等は省略...

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("テトリス")

clock = pygame.time.Clock()

field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]

### --- Playerクラス定義は省略（あなたのままでOK） --- ###

def init_field():
    global field
    field = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]

def draw_start_screen():
    screen.fill(BLACK)
    font = pygame.font.SysFont(None, 60)
    title = font.render("テトリス", True, WHITE)
    rect = title.get_rect(center=(SCREEN_WIDTH // 2, 120))
    screen.blit(title, rect)
    # ボタン
    font2 = pygame.font.SysFont(None, 40)
    solo_rect = pygame.Rect(SCREEN_WIDTH//2-120, 180, 240, 60)
    coop_rect = pygame.Rect(SCREEN_WIDTH//2-120, 270, 240, 60)
    pygame.draw.rect(screen, (50,200,250), solo_rect)
    pygame.draw.rect(screen, (50,250,100), coop_rect)
    solo_text = font2.render("ソロプレイ", True, WHITE)
    coop_text = font2.render("協力プレイ", True, WHITE)
    screen.blit(solo_text, solo_text.get_rect(center=solo_rect.center))
    screen.blit(coop_text, coop_text.get_rect(center=coop_rect.center))
    return solo_rect, coop_rect

def draw_gameover_screen():
    screen.fill(BLACK)
    font = pygame.font.SysFont(None, 72)
    text = font.render("GAME OVER", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2-20))
    screen.blit(text, rect)
    font2 = pygame.font.SysFont(None, 36)
    msg = font2.render("クリックでスタート画面に戻る", True, WHITE)
    msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2+40))
    screen.blit(msg, msg_rect)
def draw_gameclear_screen():
    screen.fill(BLACK)
    font = pygame.font.SysFont(None, 72)
    text = font.render("CLEAR!", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2-20))
    screen.blit(text, rect)
    font2 = pygame.font.SysFont(None, 36)
    msg = font2.render("クリックでスタート画面に戻る", True, WHITE)
    msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2+40))
    screen.blit(msg, msg_rect)
# ------- 他の関数（draw_grid, draw_field等）は省略 ----------

# ↓↓↓ ここから状態制御の追加 ↓↓↓
mode = 'start'  # 'start', 'solo', 'coop', 'gameover', 'gameclear'

while True:
    if mode == 'start':
        solo_rect, coop_rect = draw_start_screen()
        pygame.display.update()
        # スタート画面用入力処理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if solo_rect.collidepoint(event.pos):
                    # ソロ
                    controls_p1 = {...} # 省略
                    player1 = Player(controls_p1)
                    player1.spawn_new_block()
                    lines_cleared_total = 0
                    fall_speed = 30; frame_count = 0
                    init_field()
                    mode = 'solo'
                elif coop_rect.collidepoint(event.pos):
                    # 協力
                    controls_p1 = {...}; controls_p2 = {...}
                    player1 = Player(controls_p1)
                    player2 = Player(controls_p2)
                    player1.spawn_new_block(); player2.spawn_new_block()
                    lines_cleared_total = 0
                    fall_speed = 30; frame_count = 0
                    init_field()
                    mode = 'coop'
        clock.tick(60)
    elif mode == 'solo':
        # 元のソロプレイ部分（player1のみを使う処理）
        # ...イベント処理・落下処理など...
        # ゲームオーバー判定時:
        #     mode = 'gameover'
        # クリア時: mode = 'gameclear'
        pass #（ここは今までのループ内容を入れる）
    elif mode == 'coop':
        # 元の協力プレイ（player1, player2 両方使う）
        # ...協力プレイ用処理...
        # ゲームオーバー：mode = 'gameover'
        # クリア：mode = 'gameclear'
        pass
    elif mode == 'gameover':
        draw_gameover_screen()
        pygame.display.update()
        # クリックでスタート画面に戻る
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mode = 'start'
        clock.tick(60)
    elif mode == 'gameclear':
        draw_gameclear_screen()
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mode = 'start'
        clock.tick(60)
