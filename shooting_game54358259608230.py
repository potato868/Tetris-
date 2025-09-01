import pygame
import random
import os

# Pygameの初期化
pygame.init()

# 画面のサイズ設定
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("2Dシューティングゲーム")

# 色の定義
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)
yellow = (255, 255, 0)  # 黄色を修正

# プレイヤーのプロパティ設定
player_width = 50
player_height = 50
player_x = screen_width // 2
player_y = screen_height - player_height
player_speed = 20

# 弾のプロパティ設定
bullet_width = 10
bullet_height = 10
bullet_speed = 3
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

screen = pygame.display.set_mode((screen_width, screen_height))

Font_path = os.path.join("msgothic.ttc")

# アイテム
item_width = 20
item_height = 20
item_speed = 10
items = []
item_spawn_time = pygame.time.get_ticks() + random.randint(10000, 15000)
item_acquired_time = 0  # アイテムを取得時間を保存する変数
item_effect_duration = 5000  # アイテム効果が持続する時間（5秒）

bullet_speed_x_right = 3
bullet_speed_x_left = -3
bullet_speed_y = 3

# スコアの初期化
score = 30  # スコアを修正

# 無敵の状態管理
invincible = False
invincible_start_time = 0
invincible_duration = 2000  # 2秒の無敵

# ゲームクロックの設定
clock = pygame.time.Clock()

# プレイヤーを描く関数
def draw_player(x, y):
    pygame.draw.rect(screen, white, [x, y, player_width, player_height])

# 弾を描画する関数
def draw_bullet(bullets):
    for bullet in bullets:
        pygame.draw.rect(screen, red, [bullet[0], bullet[1], bullet_width, bullet_height])

# 敵を描画する関数
def draw_enemies(enemies, color):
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
    text = font.render("ゲームオーバー", True, red)
    text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2))
    screen.blit(text, text_rect)

# ゲームクリアを描画する関数
def draw_game_clear():
    font = pygame.font.Font(Font_path,75)
    text = font.render("ゲームクリア", True, green)
    text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2))
    screen.blit(text, text_rect)

# アイテムを描画する関数
def draw_items(items, color):
    for item in items:
        pygame.draw.rect(screen, color, [item[0], item[1], item_width, item_height])

# アイテム有効時間を表示する関数
def draw_item_effect_time(remaining_time):
    font = pygame.font.SysFont(None, 25)
    text = font.render(f"Item Time Left: {remaining_time:.1f} sec", True, white)
    screen.blit(text, (10, 40))

# アイテムの効果で３方向に弾を描画する関数
def bullet_append(item_flag, bullets, bullet_speed_x_right, bullet_speed_x_left, bullet_speed_y):
    current_time = pygame.time.get_ticks()
    if current_time - item_acquired_time <= item_effect_duration and item_flag == True:
        bullets.append([player_x + player_width // 2, player_y, bullet_speed_x_right, bullet_speed_y])
        bullets.append([player_x + player_width // 2, player_y, 0, bullet_speed_y])
        bullets.append([player_x + player_width // 2, player_y, bullet_speed_x_left, bullet_speed_y])

    else:
        bullets.append([player_x + player_width // 2, player_y, 0, bullet_speed_y])


    '''
    if not item_flag:
        bullets.append([player_x + player_width // 2, player_y, 0, bullet_speed_y])

    elif current_time - item_acquired_time <= item_effect_duration:

        bullets.append([player_x + player_width // 2, player_y, bullet_speed_x_right, bullet_speed_y])
        bullets.append([player_x + player_width // 2, player_y, 0, bullet_speed_y])
        bullets.append([player_x + player_width // 2, player_y, bullet_speed_x_left, bullet_speed_y])

    else:
        item_flag == False
    '''



def bullet_move(bullets):
    for bullet in bullets:
        bullet[1] -= bullet[3]
        bullet[0] -= bullet[2]

# メインゲームループ
running = True
item_flag = False
shoot = False  # 新しい変数を追加して弾の発射を制御

while running:
    screen.fill(black)  # 画面を黒で塗りつぶす

    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False  # ウィンドウが閉じられたらゲームループを終了
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                shoot = True  # スペースキーが押されたら弾を発射

    # プレイヤーの移動処理
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < screen_width - player_width:
        player_x += player_speed
    if keys[pygame.K_SPACE]:
        bullet_append(item_flag, bullets, bullet_speed_x_right, bullet_speed_x_left, bullet_speed_y)

    # 弾の移動処理
    bullet_move(bullets)
    bullets = [bullet for bullet in bullets if bullet[1] > 0]  # 画面外に出た弾をリストから削除

    # アイテムの移動処理
    if random.randint(1, 250) == 1:
        items.append([random.randint(0, screen_width - item_width), 0])

    for item in items:
        item[1] += item_speed
        if item[1] > screen_height:
            items.remove(item)  # 画面外に出たアイテムをリストから削除

    # アイテムとプレイヤーの衝突
    for item in items:
        if player_x < item[0] + item_width and player_x + player_width > item[0] and player_y < item[1] + item_height and player_y + player_height > item[1]:
            item_flag = True
            items.remove(item)
            score += 10
            item_acquired_time = pygame.time.get_ticks()
        
    # 敵の移動処理
    if random.randint(1, 40) == 1:
        enemies.append([random.randint(0, screen_width - enemy_width), 0])

    for enemy in enemies:
        enemy[1] += enemy_speed
        if enemy[1] > screen_height:
            enemies.remove(enemy)  # 画面外に出た敵をリストから削除

     #新しい敵の移動処理    

    if random.randint(1, 80) == 1:
        enemies2.append([random.randint(0, screen_width - enemy_width2), 0])
    for enemy in enemies2:
        enemy[1] += enemy_speed2
        if enemy[1] > screen_height:
            enemies2.remove(enemy)
    #一時リストを作成して、削除対象の弾と敵を保存する
    bullets_to_remove = []
    enemies_to_remove = []
    enemies2_to_remove = []

    
    # 衝突判定とスコアの更新
    for enemy in enemies:
        for bullet in bullets:
            if bullet[0] > enemy[0] and bullet[0] < enemy[0] + enemy_width and bullet[1] > enemy[1] and bullet[1] < enemy[1] + enemy_height:
                bullets_to_remove.append(bullet)
                enemies_to_remove.append(enemy)
                #bullets.remove(bullet)
                #enemies.remove(enemy)
                score += 1  # スコアを増やす
 
            elif player_x < enemy[0] + enemy_width and player_y < enemy[1] + enemy_height and player_y + player_height > enemy[1] and player_x + player_width > enemy[0]:
                enemies_to_remove.append(enemy)
                score -= 5  # 敵と衝突した場合のスコアを減らす

    # 衝突判定(敵2)
    for enemy in enemies2:
        
        for bullet in bullets:
            if bullet[0] > enemy[0] and bullet[0] < enemy[0] + enemy_width and bullet[1] > enemy[1] and bullet[1] < enemy[1] + enemy_height:
                bullets_to_remove.append(bullet)
                enemies2_to_remove.append(enemy)
                #bullets.remove(bullet)
                #enemies2.remove(enemy)
                score += 5

            elif player_x < enemy[0] + enemy_width and player_x + player_width > enemy[0] and player_y < enemy[1] + enemy_height and player_y + player_height > enemy[1]:
                enemies2_to_remove.append(enemy )
                score -= 10

    for bullet in bullets_to_remove:
        if bullet in bullets:
            bullets.remove(bullet)
    for enemy  in enemies_to_remove:
        if enemy in enemies:
            enemies.remove(enemy)
    for enemy in enemies2_to_remove:
        if enemy in enemies2:
            enemies2.remove(enemy)


    # ゲームオーバーの判定
    if score < 0:
        draw_game_over()
        pygame.display.update()
        pygame.time.wait(2000)
        running = False

    # ゲームクリアの判定
    elif score >= 300:
        draw_game_clear()
        pygame.display.update()
        pygame.time.wait(2000)
        running = False

    # 各描画関数の呼び出し
    draw_score(score)
    draw_player(player_x, player_y)
    draw_bullet(bullets)
    draw_enemies(enemies, white)
    draw_items(items, yellow)
    draw_enemies(enemies2, green)

    pygame.display.update()  # 画面を更新
    clock.tick(60)  # 60FPSを維持

pygame.quit()  # Pygame