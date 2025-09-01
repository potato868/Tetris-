import pygame
import time

# Pygameの初期化
pygame.init()
pygame.mixer.init()  # ミキサーの初期化

# 効果音の読み込み
shoot_sound = pygame.mixer.Sound('shoot.mp3')  # 音声ファイルのパスを指定

# 効果音を再生
shoot_sound.play()

# 効果音が再生されるのを待つために少し待機
time.sleep(2)  # 2秒待つ（音の長さに合わせて調整）

# Pygameを終了
pygame.quit()