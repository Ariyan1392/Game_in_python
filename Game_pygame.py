import pygame
import sys
import time

# --- تلاش برای درست نمایش دادن متن فارسی ---
try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def shape(text):
        return get_display(arabic_reshaper.reshape(text))
except ImportError:
    def shape(text):
        return text  # بدون کتابخانه هم کار می‌کنه (فقط حروف جدا نمایش داده میشه)

# --- راه‌اندازی اولیه ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("pygame")
clock = pygame.time.Clock()

# فونت (Tahoma فارسی رو ساپورت می‌کنه)
try:
    font = pygame.font.SysFont("tahoma", 60, bold=True)
    small_font = pygame.font.SysFont("tahoma", 24)
except:
    font = pygame.font.Font(None, 70)
    small_font = pygame.font.Font(None, 30)

# --- تنظیمات مربع بازیکن ---
player_size = 50
player_x, player_y = 100, 100
speed = 5

# --- تنظیمات مربع ثابت (دشمن) ---
enemy_size = 60
enemy_x, enemy_y = 500, 300

# --- وضعیت بازی ---
game_over = False
game_over_time = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # --- کنترل با WASD ---
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player_x -= speed
        if keys[pygame.K_d]:
            player_x += speed
        if keys[pygame.K_w]:
            player_y -= speed
        if keys[pygame.K_s]:
            player_y += speed

        # جلوگیری از خروج از صفحه
        player_x = max(0, min(WIDTH - player_size, player_x))
        player_y = max(0, min(HEIGHT - player_size, player_y))

        # --- بررسی برخورد دو مربع ---
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        enemy_rect  = pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size)

        if player_rect.colliderect(enemy_rect):
            game_over = True
            game_over_time = time.time()

    # --- رسم صفحه ---
    screen.fill((30, 30, 45))

    # مربع بازیکن (آبی)
    pygame.draw.rect(screen, (0, 200, 255),
                     (player_x, player_y, player_size, player_size))
    # مربع ثابت (قرمز)
    pygame.draw.rect(screen, (255, 80, 80),
                     (enemy_x, enemy_y, enemy_size, enemy_size))

    # متن راهنما
    hint = small_font.render(shape("pygame"), True, (200, 200, 200))
    screen.blit(hint, (20, HEIGHT - 40))

    # --- اگر بازی تمام شد ---
    if game_over:
        text = font.render(shape("finsh and you winer"), True, (255, 255, 255))
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, rect)

        # بعد از ۳ ثانیه بسته بشه
        if time.time() - game_over_time >= 3:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

