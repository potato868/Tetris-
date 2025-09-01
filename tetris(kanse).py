import pygame
import random
import sys

pygame.init()

# Cell size and default dimensions for solo and coop
CELL_SIZE = 30
SOLO_COLS, SOLO_ROWS = 10, 20
COOP_COLS, COOP_ROWS = 15, 20   # coopサイズを15x20に変更

BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)

# Block colors
COLORS = [
    (0, 255, 255),   # I
    (0, 0, 255),     # J
    (255, 165, 0),   # L
    (255, 255, 0),   # O
    (0, 255, 0),     # S
    (128, 0, 128),   # T
    (255, 0, 0),     # Z
]

# Block shapes
BLOCKS = [
    [[0,0,0,0],[1,1,1,1],[0,0,0,0],[0,0,0,0]],    # I
    [[1,0,0],[1,1,1],[0,0,0]],                    # J
    [[0,0,1],[1,1,1],[0,0,0]],                    # L
    [[1,1],[1,1]],                                # O
    [[0,1,1],[1,1,0],[0,0,0]],                    # S
    [[0,1,0],[1,1,1],[0,0,0]],                    # T
    [[1,1,0],[0,1,1],[0,0,0]],                    # Z
]

font = pygame.font.SysFont(None, 36)
font_large = pygame.font.SysFont(None, 72)
font_medium = pygame.font.SysFont(None, 40)

def init_field(cols, rows):
    return [[BLACK for _ in range(cols)] for _ in range(rows)]

class Player:
    def __init__(self, controls):
        self.controls = controls
        self.current_block = None
        self.current_color = None
        self.position = [0, 0]
        self.previous_block_idx = -1

    def spawn_new_block(self):
        idx = random.randint(0, len(BLOCKS)-1)
        while idx == self.previous_block_idx:
            idx = random.randint(0, len(BLOCKS)-1)
        self.previous_block_idx = idx
        self.current_block = [row[:] for row in BLOCKS[idx]]
        self.current_color = COLORS[idx]
        # プレイヤーのブロック位置は COLS を参照（グローバル）して中央にスポーン
        self.position = [COLS // 2 - len(self.current_block[0]) // 2, 0]

    def rotate_block(self, field):
        size = len(self.current_block)
        rotated = [[0]*size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                rotated[i][j] = self.current_block[size - j - 1][i]
        if can_move(rotated, self.position[0], self.position[1], field):
            self.current_block = rotated

    def move(self, dx, dy, field):
        nx = self.position[0] + dx
        ny = self.position[1] + dy
        if can_move(self.current_block, nx, ny, field):
            self.position = [nx, ny]

    def hard_drop(self, field):
        px, py = self.position
        while can_move(self.current_block, px, py + 1, field):
            py += 1
        self.position = [px, py]
        fix_block(self, field)

def can_move(shape, pos_x, pos_y, field):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                fx, fy = pos_x + x, pos_y + y
                if fx < 0 or fx >= COLS or fy >= ROWS:
                    return False
                if fy >= 0 and field[fy][fx] != BLACK:
                    return False
    return True

def fix_block(player, field):
    px, py = player.position
    for y, row in enumerate(player.current_block):
        for x, cell in enumerate(row):
            if cell:
                fx, fy = px + x, py + y
                if 0 <= fx < COLS and 0 <= fy < ROWS:
                    field[fy][fx] = player.current_color

def clear_lines(field):
    new_field = []
    lines_cleared = 0
    for row in field:
        if all(cell != BLACK for cell in row):
            lines_cleared += 1
        else:
            new_field.append(row)
    for _ in range(lines_cleared):
        new_field.insert(0, [BLACK for _ in range(COLS)])
    return new_field, lines_cleared

def draw_grid(screen):
    for x in range(COLS+1):
        pygame.draw.line(screen, WHITE, (x*CELL_SIZE,0), (x*CELL_SIZE,SCREEN_HEIGHT))
    for y in range(ROWS+1):
        pygame.draw.line(screen, WHITE, (0,y*CELL_SIZE), (SCREEN_WIDTH,y*CELL_SIZE))

def draw_field(screen, field):
    for y in range(ROWS):
        for x in range(COLS):
            color = field[y][x]
            if color != BLACK:
                rect = pygame.Rect(x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

def draw_block(screen, player):
    px, py = player.position
    for y, row in enumerate(player.current_block):
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect((px+x)*CELL_SIZE, (py+y)*CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, player.current_color, rect)
                pygame.draw.rect(screen, WHITE, rect, 2)

def draw_start_screen(screen):
    screen.fill(BLACK)
    title = font_large.render("TETRIS", True, WHITE)
    rect = title.get_rect(center=(SCREEN_WIDTH//2, 120))
    screen.blit(title, rect)
    solo_rect = pygame.Rect(SCREEN_WIDTH//2 - 120, 180, 240, 60)
    coop_rect = pygame.Rect(SCREEN_WIDTH//2 - 120, 270, 240, 60)
    pygame.draw.rect(screen, (50,200,250), solo_rect)
    pygame.draw.rect(screen, (50,250,100), coop_rect)
    solo_text = font_medium.render("Solo Play", True, WHITE)
    coop_text = font_medium.render("Co-op Play", True, WHITE)
    screen.blit(solo_text, solo_text.get_rect(center=solo_rect.center))
    screen.blit(coop_text, coop_text.get_rect(center=coop_rect.center))
    return solo_rect, coop_rect

def draw_gameover_screen(screen):
    screen.fill(BLACK)
    text = font_large.render("GAME OVER", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20))
    screen.blit(text, rect)
    msg = font_medium.render("Click to return to start", True, WHITE)
    screen.blit(msg, msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40)))

def draw_gameclear_screen(screen):
    screen.fill(BLACK)
    text = font_large.render("CLEAR!", True, WHITE)
    rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20))
    screen.blit(text, rect)
    msg = font_medium.render("Click to return to start", True, WHITE)
    screen.blit(msg, msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40)))

def calc_fall_speed(base_speed, clear_counter):
    return max(5, int(base_speed / (1.1 ** clear_counter)))

def start_game(selected_mode):
    global COLS, ROWS, SCREEN_WIDTH, SCREEN_HEIGHT, screen, field, player1, player2
    global mode, lines_cleared_total, fall_speed, frame_count, clear_line_goal, base_speed

    if selected_mode == 'solo':
        COLS, ROWS = SOLO_COLS, SOLO_ROWS
        SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        clear_line_goal = 40
        controls_p1 = {
            'left': pygame.K_a,
            'right': pygame.K_d,
            'down': pygame.K_s,
            'rotate': pygame.K_w,
            'hard_drop': pygame.K_z
        }
        player1 = Player(controls_p1)
        player1.spawn_new_block()
        player2 = None
        base_speed = 40

    elif selected_mode == 'coop':
        COLS, ROWS = COOP_COLS, COOP_ROWS
        SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        clear_line_goal = 25
        controls_p1 = {
            'left': pygame.K_a,
            'right': pygame.K_d,
            'down': pygame.K_s,
            'rotate': pygame.K_w,
            'hard_drop': pygame.K_z
        }
        controls_p2 = {
            'left': pygame.K_LEFT,
            'right': pygame.K_RIGHT,
            'down': pygame.K_DOWN,
            'rotate': pygame.K_UP,
            'hard_drop': pygame.K_SPACE
        }
        player1 = Player(controls_p1)
        player1.spawn_new_block()
        player2 = Player(controls_p2)
        player2.spawn_new_block()
        base_speed = 30

    lines_cleared_total = 0
    frame_count = 0
    fall_speed = calc_fall_speed(base_speed, clear_counter)
    field = init_field(COLS, ROWS)
    mode = selected_mode

# 初期状態
mode = 'start'
clear_counter = 0
player1 = None
player2 = None
field = None
# 開始画面はcoop プレイサイズと同じに設定
COLS, ROWS = COOP_COLS, COOP_ROWS
SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
lines_cleared_total = 0
fall_speed = 40
frame_count = 0
clear_line_goal = 40
base_speed = 40

while True:
    if mode == 'start':
        solo_rect, coop_rect = draw_start_screen(screen)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if solo_rect.collidepoint(event.pos):
                    clear_counter = 0
                    start_game('solo')
                elif coop_rect.collidepoint(event.pos):
                    clear_counter = 0
                    start_game('coop')
        clock.tick(60)

    elif mode == 'solo' or mode == 'coop':
        screen.fill(BLACK)
        draw_grid(screen)
        draw_field(screen, field)
        draw_block(screen, player1)
        if mode == 'coop':
            draw_block(screen, player2)

        text = font.render(f"Lines cleared: {lines_cleared_total}/{clear_line_goal}", True, WHITE)
        screen.blit(text, (5, 5))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                # Player 1 controls
                if event.key == player1.controls['left']:
                    player1.move(-1, 0, field)
                elif event.key == player1.controls['right']:
                    player1.move(1, 0, field)
                elif event.key == player1.controls['down']:
                    player1.move(0, 1, field)
                elif event.key == player1.controls['rotate']:
                    player1.rotate_block(field)
                elif event.key == player1.controls['hard_drop']:
                    player1.hard_drop(field)
                    field, cleared = clear_lines(field)
                    lines_cleared_total += cleared
                    player1.spawn_new_block()
                    if not can_move(player1.current_block, player1.position[0], player1.position[1], field):
                        mode = 'gameover'

                # Player 2 controls if coop
                if mode == 'coop' and player2 is not None:
                    if event.key == player2.controls['left']:
                        player2.move(-1, 0, field)
                    elif event.key == player2.controls['right']:
                        player2.move(1, 0, field)
                    elif event.key == player2.controls['down']:
                        player2.move(0, 1, field)
                    elif event.key == player2.controls['rotate']:
                        player2.rotate_block(field)
                    elif event.key == player2.controls['hard_drop']:
                        player2.hard_drop(field)
                        field, cleared = clear_lines(field)
                        lines_cleared_total += cleared
                        player2.spawn_new_block()
                        if not can_move(player2.current_block, player2.position[0], player2.position[1], field):
                            mode = 'gameover'

        frame_count += 1
        if frame_count >= fall_speed:
            # Player 1 auto drop
            if can_move(player1.current_block, player1.position[0], player1.position[1] + 1, field):
                player1.position[1] += 1
            else:
                fix_block(player1, field)
                field, cleared = clear_lines(field)
                lines_cleared_total += cleared
                player1.spawn_new_block()
                if not can_move(player1.current_block, player1.position[0], player1.position[1], field):
                    mode = 'gameover'

            # Player 2 auto drop
            if mode == 'coop' and player2 is not None:
                if can_move(player2.current_block, player2.position[0], player2.position[1] + 1, field):
                    player2.position[1] += 1
                else:
                    fix_block(player2, field)
                    field, cleared = clear_lines(field)
                    lines_cleared_total += cleared
                    player2.spawn_new_block()
                    if not can_move(player2.current_block, player2.position[0], player2.position[1], field):
                        mode = 'gameover'

            frame_count = 0

        if lines_cleared_total >= clear_line_goal:
            mode = 'gameclear'

        pygame.display.update()
        clock.tick(60)

    elif mode == 'gameover':
        draw_gameover_screen(screen)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # 開始画面と同じくcoopサイズでモード切替時に画面更新
                COLS, ROWS = COOP_COLS, COOP_ROWS
                SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
                screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
                mode = 'start'
        clock.tick(60)

    elif mode == 'gameclear':
        draw_gameclear_screen(screen)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                clear_counter += 1
                # 開始画面と同じくcoopサイズでモード切替時に画面更新
                COLS, ROWS = COOP_COLS, COOP_ROWS
                SCREEN_WIDTH, SCREEN_HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE
                screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
                mode = 'start'
        clock.tick(60)
