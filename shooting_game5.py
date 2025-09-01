import pygame
import random

# Pygameの初期化
pygame.init()

# 画面のサイズ設定
screen_width = 800
screen_hight = 600
screen = pygame.display.set_mode((screen_width, screen_hight))
pygame.display.set_caption("2D Shooting Game")

# 色の定義
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255 , 0)
yellow = (255, 255, 255)

# プレイヤーの属性設定
player_width = 50
player_height = 50
player_x = screen_width // 2
player_y = screen_hight - player_height
player_speed = 20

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

# 新しい敵の属性設定
enemy_width2 = 15
enemy_height2 = 15
enemy_speed2 = 4
enemies2 = []  # 新しい敵を保存するリスト

# アイテム

item_width = 10
item_hight = 10
item_speed = 20
items = []

# スコアの初期化
score = 30

# 無敵の状態管理
invincible = False
invincible_start_time = 0
invincible_duration = 2000  # 2秒の無敵

invincible2 = False
invincible2_start_time = 0
invincible2_duration = 2000  # 2秒の無敵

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
def draw_enemy(enemies, color):
    for enemy in enemies:
        pygame.draw.rect(screen, color, [enemy[0], enemy[1], enemy_width, enemy_height])

# スコアを描画する関数
def draw_score(score):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Score: " + str(score), True, white)
    screen.blit(text, (10, 10))

# ゲームオーバーを描画する関数
def draw_game_over():
    font = pygame.font.SysFont(None, 75)
    text = font.render("GAME OVER", True, red)
    text_rect = text.get_rect(center=(screen_width // 2, screen_hight // 2))
    screen.blit(text, text_rect)

#　ゲームクリアを描画する関数
def drow_game_clear():
    font = pygame.font.SysFont(None, 75)
    text = font.render("GAME CLEAR", True, green)
    text_rect = text.get_rect(conter=(screen_width // 2, screen_hight // 2))
    screen.blit(text, text_rect)

#　アイテムを描画する関数
def draw_items(items, color):
    for item in items:
        pygame.draw.rect(screen, color, [item[0], item[1], item_width, item_hight])

# メインゲームループ
running = True
while running:
    screen.fill(black)  # 画面を黒で塗りつぶす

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

    # アイテムの移動処理
    if random.randint(1,20) == 1:
        #アイテムをランダムに生成
        items.append([random.randint(0, screen_width - item_width),0])
    for item in items:
        item[1] -= item_speed
        if item[1] < 0:
            items.remove(item)

    #アイテムとプレイヤーの衝突判定
    for item in items:
        if player_x < item[0] + item_width and player_x + player_width > item[0] and player_y < item[1] + item_hight and player_y + player_height > item[1]:
            items.remove(item)
            score += 10
    
    # 敵の移動処理
    if random.randint(1, 25) == 1:
        # 敵をランダムに生成
        enemies.append([random.randint(0, screen_width - enemy_width), 0])
    for enemy in enemies:
        enemy[1] += enemy_speed  # 敵を下方向に移動
        if enemy[1] > screen_hight:
            enemies.remove(enemy)  # 画面外に出た敵をリストから削除

    if random.randint(1, 50) == 1:
        enemies2.append([random.randint(0, screen_width - enemy_width2), 0])
    for enemy in enemies2:
        enemy[1] += enemy_speed2
        if enemy[1] > screen_hight:
            enemies2.remove(enemy)

    # 衝突判定とスコアの更新
    for enemy in enemies:
        for bullet in bullets:
            if bullet[0] > enemy[0] and bullet[0] < enemy[0] + enemy_width and bullet[1] > enemy[1] and bullet[1] < enemy[1] + enemy_height:
                # 弾と敵が衝突した場合、両方をリストから削除
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1  # スコアを増やす
        if player_x < enemy[0] + enemy_width  and player_y < enemy[1] + enemy_height and player_y + player_height > enemy[1] and player_x + player_width > enemy[0]:
            # プレイヤーが敵と衝突した場合
            enemies.remove(enemy)
            score -= 5  # スコアを減らす

    
    for enemy in enemies2:
        for bullet in bullets:
            if bullet[0] > enemy[0] and bullet[0] < enemy[0] + enemy_width and bullet[1] > enemy[1] and bullet[1] < enemy[1] + enemy_height:
                bullets.remove(bullet)
                enemies2.remove(enemy)
                score += 5
        if player_x < enemy[0] + enemy_width and player_x + player_width > enemy[0] and player_y < enemy[1] + enemy_height and player_y + player_height > enemy[1]:
            enemies2.remove(enemy)
            score -= 10

    
    if score < 0:
        game_over = True
        # ゲームオーバーのメッセージを表示
        draw_game_over()

    if score > 300:
        game_clear = True
        draw_game_over

    else:
        draw_score(score)
        draw_player(player_x, player_y)
        draw_bullet(bullets)
        draw_enemy(enemies, white)
        draw_enemy(enemies2, green)
        draw_items(items, yellow)

    pygame.display.update()  # 画面を更新
    clock.tick(60)  # 60FPSを維持

pygame.quit()  # Pygameを終了
