import pygame
import random
import math

# 初期化
pygame.init()

# 画面サイズ
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ゾンビゲーム")

# 色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# プレイヤー
player_pos = [WIDTH // 2, HEIGHT // 2]
player_radius = 20
player_speed = 5

# 弾
bullets = []
bullet_speed = 10
bullet_radius = 5

# ゾンビ
zombies = []
zombie_speed = 1
zombie_radius = 20
SPAWN_DISTANCE = 200

# ゲームループ制御
clock = pygame.time.Clock()
run = True

def spawn_zombie():
    while True:
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        dist = math.hypot(player_pos[0] - x, player_pos[1] - y)
        if dist > SPAWN_DISTANCE:
            zombies.append([x, y])
            break

def move_zombies():
    for zombie in zombies:
        dx = player_pos[0] - zombie[0]
        dy = player_pos[1] - zombie[1]
        dist = math.hypot(dx, dy)
        if dist != 0:
            zombie[0] += zombie_speed * dx / dist
            zombie[1] += zombie_speed * dy / dist

def draw_window():
    win.fill(BLACK)
    # プレイヤー描画
    pygame.draw.circle(win, GREEN, (int(player_pos[0]), int(player_pos[1])), player_radius)
    # 弾描画
    for bullet in bullets:
        pygame.draw.circle(win, WHITE, (int(bullet[0]), int(bullet[1])), bullet_radius)
    # ゾンビ描画
    for zombie in zombies:
        pygame.draw.circle(win, RED, (int(zombie[0]), int(zombie[1])), zombie_radius)
    pygame.display.update()

def handle_bullets():
    for bullet in bullets[:]:
        bullet[0] += bullet[2] * bullet_speed
        bullet[1] += bullet[3] * bullet_speed
        # 画面外に出たら削除
        if not (0 <= bullet[0] <= WIDTH and 0 <= bullet[1] <= HEIGHT):
            bullets.remove(bullet)

def check_collisions():
    global zombies
    for bullet in bullets[:]:
        for zombie in zombies[:]:
            dist = math.hypot(bullet[0] - zombie[0], bullet[1] - zombie[1])
            if dist < zombie_radius + bullet_radius:
                if zombie in zombies: zombies.remove(zombie)
                if bullet in bullets: bullets.remove(bullet)
                break

# メインループ
spawn_timer = 0
while run:
    clock.tick(60)
    spawn_timer += 1
    if spawn_timer > 60:  # 約1秒ごとにゾンビスポーン
        spawn_zombie()
        spawn_timer = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        # 弾を撃つ
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            dx = mx - player_pos[0]
            dy = my - player_pos[1]
            dist = math.hypot(dx, dy)
            if dist != 0:
                dir_x = dx / dist
                dir_y = dy / dist
                bullets.append([player_pos[0], player_pos[1], dir_x, dir_y])

    # キー入力
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_pos[1] += player_speed

    # ゲームの状態更新
    move_zombies()
    handle_bullets()
    check_collisions()
    draw_window()

pygame.quit()
