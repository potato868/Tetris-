import pygame
import random

# Pygameの初期化
pygame.init()

# 画面のサイズ設定
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("2D Shooting Game")

# 色の定義
white = (1, 248, 216)
black = (64, 55, 196)
red = (26, 86, 254)

# プレイヤーの属性設定
player_width = 72
player_height = 3
player_x = screen_width // 2
player_y = screen_height - player_height
player_speed = 40

# 弾の属性設定
bullet_width = 10
bullet_height = 10
bullet_speed = 7
bullets = []  # 弾を保存するリスト

# 敵の属性設定
enemy_width = 25
enemy_height = 25
enemy_speed = 2
enemies = []  # 敵を保存するリスト

# スコアの初期化
score = 0

# ゲームクロックの設定
clock = pygame.time.Clock()

# プレイヤーを描画する関数
def draw_player(x, y):
    pygame.draw.rect(screen, white, [x, y, player_width, player_height])

# 弾を描画する関数
def draw_bullet(bullets):
    for bullet in bullets:
        pygame.draw.rect(screen, red, [bullet[0], bullet[1], bullet_width, bullet_height])

# 敵を描画する関数
def draw_enemy(enemies):
    for enemy in enemies:
        pygame.draw.rect(screen, red, [enemy[0], enemy[1], enemy_width, enemy_height])

# スコアを描画する関数
def draw_score(score):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Score: " + str(score), True, white)
    screen.blit(text, (10, 10))

# メインゲームループ
running = True
while running:
    screen.fill(black)  # 画面を赤で塗りつぶす

    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False  # ウィンドウが閉じられたらゲームループを終了

    # プレイヤーの移動処理
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < screen_width - player_width:
        player_x += player_speed
    if keys[pygame.K_SPACE]:
        # 弾を発射
        bullets.append([player_x + player_width // 2, player_y])

    # 弾の移動処理
    for bullet in bullets:
        bullet[1] -= bullet_speed  # 弾を上方向に移動
        if bullet[1] < 0:
            bullets.remove(bullet)  # 画面外に出た弾をリストから削除

    # 敵の移動処理
    if random.randint(1, 20) == 1:
        # 敵をランダムに生成
        enemies.append([random.randint(0, screen_width - enemy_width), 0])
    for enemy in enemies:
        enemy[1] += enemy_speed  # 敵を下方向に移動
        if enemy[1] > screen_height:
            enemies.remove(enemy)  # 画面外に出た敵をリストから削除

    # 衝突判定とスコアの更新
    for enemy in enemies:
        for bullet in bullets:
            if bullet[0] > enemy[0] and bullet[0] < enemy[0] + enemy_width and bullet[1] > enemy[1] and bullet[1] < enemy[1] + enemy_height:
                # 弾と敵が衝突した場合、両方をリストから削除
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1  # スコアを増やす
    
    for enemy in enemies:
        if player_x > enemy[0] and player_x > enemy[0] + enemy_width and player_y > enemy[1] and player_y < enemy[1] + enemy_height:
            score -= 5

    draw_player(player_x, player_y)
    draw_bullet(bullets)
    draw_enemy(enemies)
    draw_score(score)

    pygame.display.update()  # 画面を更新
    clock.tick(60)  # 60FPSを維持

pygame.quit()  # Pygameを終了
