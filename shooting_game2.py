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
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# プレイヤーの属性設定
player_width = 50
player_height = 50
player_x = screen_width // 2
player_y = screen_height - player_height
player_speed = 5

# 弾の属性設定
bullet_width = 5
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

    # 画面に描画
    draw_player(player_x, player_y)
    draw_bullet(bullets)
    draw_enemy(enemies)
    draw_score(score)

    pygame.display.update()  # 画面を更新
    clock.tick(60)  # 60FPSを維持

pygame.quit()  # Pygameを終了

import pygame
import sys
import random


# 初期化
pygame.init()


# 画面サイズと色の設定
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Shooting Game")


# 色の定義
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


# プレイヤーのクラス
class Player(pygame.sprite.Sprite):
    def __init__(self):#init            
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.centerx = screen_width // 2
        self.rect.bottom = screen_height - 10
        self.speed_x = 0


    def update(self):
        # キー入力の処理
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_LEFT]:
            self.speed_x = -5
        elif keystate[pygame.K_RIGHT]:
            self.speed_x = 5
        else:
            self.speed_x = 0


        # プレイヤーの移動範囲の制限
        self.rect.x += self.speed_x
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.left < 0:
            self.rect.left = 0


    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)


# 弾のクラス
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((10, 20))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed_y = -10


    def update(self):
        self.rect.y += self.speed_y
        # 画面外に出たら削除
        if self.rect.bottom < 0:
            self.kill()


# 敵のクラス
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(screen_width - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speed_y = random.randrange(1, 5)


    def update(self):
        self.rect.y += self.speed_y
        if self.rect.top > screen_height + 10:
            self.rect.x = random.randrange(screen_width - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.speed_y = random.randrange(1, 5)


# スプライトグループの作成
all_sprites = pygame.sprite.Group()
bullets = pygame.sprite.Group()
enemies = pygame.sprite.Group()


# プレイヤーの作成
player = Player()
all_sprites.add(player)


# 敵の作成
for _ in range(10):
    enemy = Enemy()
    all_sprites.add(enemy)
    enemies.add(enemy)


# ゲームループ
running = True
while running:
    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()


    # ゲームの更新
    all_sprites.update()


    # 敵と弾の衝突判定
    hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
    for hit in hits:
        enemy = Enemy()
        all_sprites.add(enemy)
        enemies.add(enemy)


    # プレイヤーと敵の衝突判定
    hits = pygame.sprite.spritecollide(player, enemies, False)
    if hits:
        running = False


    # 画面描画
    screen.fill(WHITE)
    all_sprites.draw(screen)
    pygame.display.flip()


# ゲーム終了
pygame.quit()
sys.exit()
