import pygame
import sys

# 定数
SIZE = 8           # 盤面のサイズ
CELL = 60          # マスの1辺（ドット）
BOARD_SIZE = SIZE * CELL
STONE_RADIUS = CELL // 2 - 4
FPS = 60

# 色
GREEN = (0, 128, 0)
BLACK = (30, 30, 30)
WHITE = (230, 230, 230)
BG = (0, 90, 0)
LINE = (240, 200, 80)

# ゲーム状態
STATE_TITLE = "title"
STATE_PLAY = "play"
STATE_END  = "end"

EMPTY = 0
BLACK_STONE = 1
WHITE_STONE = 2

DIRECTIONS = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

def init_board():
    board = [[EMPTY]*SIZE for _ in range(SIZE)]
    board[3][3], board[4][4] = WHITE_STONE, WHITE_STONE
    board[3][4], board[4][3] = BLACK_STONE, BLACK_STONE
    return board

def draw_title(screen, font_l, font_s):
    screen.fill(GREEN)
    title = font_l.render("オセロ", True, WHITE)
    msg = font_s.render("クリックでスタート", True, LINE)
    screen.blit(title, (BOARD_SIZE//2 - title.get_width()//2, BOARD_SIZE//3))
    screen.blit(msg, (BOARD_SIZE//2 - msg.get_width()//2, BOARD_SIZE//2))

def draw_board(screen, board):
    screen.fill(BG)
    # グリッド
    for y in range(SIZE+1):
        pygame.draw.line(screen, LINE, (0, y*CELL), (BOARD_SIZE, y*CELL), 2)
    for x in range(SIZE+1):
        pygame.draw.line(screen, LINE, (x*CELL, 0), (x*CELL, BOARD_SIZE), 2)
    # 石
    for y in range(SIZE):
        for x in range(SIZE):
            if board[y][x] == BLACK_STONE:
                pygame.draw.circle(screen, BLACK, (x*CELL + CELL//2, y*CELL + CELL//2), STONE_RADIUS)
            elif board[y][x] == WHITE_STONE:
                pygame.draw.circle(screen, WHITE, (x*CELL + CELL//2, y*CELL + CELL//2), STONE_RADIUS)

def draw_info(screen, font_s, turn, black_cnt, white_cnt):
    txt = "●(黒):{}   ○(白):{}   手番:{}".format(
        black_cnt, white_cnt, "●" if turn==BLACK_STONE else "○"
    )
    msg = font_s.render(txt, True, LINE)
    screen.blit(msg, (10, BOARD_SIZE + 10))

def draw_end(screen, font_l, font_s, black_cnt, white_cnt):
    screen.fill(GREEN)
    msg1 = font_l.render("ゲーム終了", True, WHITE)
    if black_cnt > white_cnt:
        result = "●黒の勝ち！"
    elif white_cnt > black_cnt:
        result = "○白の勝ち！"
    else:
        result = "引き分け"
    msg2 = font_l.render(result, True, LINE)
    msg3 = font_s.render("クリックでタイトルへ", True, LINE)
    msg4 = font_s.render("黒:{}  白:{}".format(black_cnt, white_cnt), True, WHITE)
    screen.blit(msg1, (BOARD_SIZE//2-msg1.get_width()//2, BOARD_SIZE//3))
    screen.blit(msg2, (BOARD_SIZE//2-msg2.get_width()//2, BOARD_SIZE//3+80))
    screen.blit(msg4, (BOARD_SIZE//2-msg4.get_width()//2, BOARD_SIZE//3+140))
    screen.blit(msg3, (BOARD_SIZE//2-msg3.get_width()//2, BOARD_SIZE//3+220))

def is_valid_move(board, x, y, color):
    if not (0 <= x < SIZE and 0 <= y < SIZE):
        return False
    if board[y][x] != EMPTY:
        return False
    opp = WHITE_STONE if color == BLACK_STONE else BLACK_STONE
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        found = False
        while 0 <= nx < SIZE and 0 <= ny < SIZE and board[ny][nx] == opp:
            nx += dx
            ny += dy
            found = True
        if found and 0 <= nx < SIZE and 0 <= ny < SIZE and board[ny][nx] == color:
            return True
    return False

def get_valid_moves(board, color):
    moves = []
    for y in range(SIZE):
        for x in range(SIZE):
            if is_valid_move(board, x, y, color):
                moves.append((x, y))
    return moves

def put_disk(board, x, y, color):
    board[y][x] = color
    opp = WHITE_STONE if color == BLACK_STONE else BLACK_STONE
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        path = []
        while 0 <= nx < SIZE and 0 <= ny < SIZE and board[ny][nx] == opp:
            path.append((nx, ny))
            nx += dx
            ny += dy
        if path and 0 <= nx < SIZE and 0 <= ny < SIZE and board[ny][nx] == color:
            for px, py in path:
                board[py][px] = color

def count_disks(board):
    b = sum(row.count(BLACK_STONE) for row in board)
    w = sum(row.count(WHITE_STONE) for row in board)
    return b, w

def main():
    pygame.init()
    screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE+50))
    pygame.display.set_caption("オセロ")
    font_l = pygame.font.SysFont(None, 72)
    font_s = pygame.font.SysFont(None, 32)
    clock = pygame.time.Clock()

    state = STATE_TITLE
    running = True

    # ゲーム用変数（スタート時は空）
    board = None
    turn = None

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if state == STATE_TITLE:
                    # ゲーム初期化
                    board = init_board()
                    turn = BLACK_STONE
                    state = STATE_PLAY
                elif state == STATE_PLAY and my < BOARD_SIZE:
                    x, y = mx // CELL, my // CELL
                    if is_valid_move(board, x, y, turn):
                        put_disk(board, x, y, turn)
                        # 手番交代
                        next_turn = WHITE_STONE if turn == BLACK_STONE else BLACK_STONE
                        if get_valid_moves(board, next_turn):
                            turn = next_turn
                        elif get_valid_moves(board, turn):
                            pass # 相手パス、自分の番
                        else:
                            # どちらも打てない→終了
                            state = STATE_END
                elif state == STATE_END:
                    state = STATE_TITLE  # タイトルに戻る

        # 描画
        if state == STATE_TITLE:
            draw_title(screen, font_l, font_s)
        elif state == STATE_PLAY:
            draw_board(screen, board)
            b, w = count_disks(board)
            draw_info(screen, font_s, turn, b, w)
            # 合法手がなければ終了
            if not (get_valid_moves(board, BLACK_STONE) or get_valid_moves(board, WHITE_STONE)):
                state = STATE_END
        elif state == STATE_END:
            b, w = count_disks(board)
            draw_end(screen, font_l, font_s, b, w)

        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
