import pygame, sys

pygame.init()

W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Платформер")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
BROWN = (139, 69, 19)
YELLOW = (255, 255, 0)
SKY_BLUE = (135, 206, 235)

px, py = 100, 500
vx, vy = 0, 0
on_ground = True

platforms = [
    [0, 550, 2500, 50], [300, 500, 120, 20], [500, 450, 120, 20], [700, 400, 120, 20],
    [900, 450, 120, 20], [1100, 400, 120, 20], [1300, 350, 120, 20], [1500, 400, 120, 20],
    [1700, 450, 120, 20], [1900, 500, 120, 20], [2100, 450, 120, 20],
    [400, 350, 80, 20], [1000, 320, 80, 20], [1600, 300, 80, 20]
]

coins = [
    [330, 470], [530, 420], [730, 370], [930, 420], [1130, 370],
    [1330, 320], [1530, 370], [1730, 420], [1930, 470], [2130, 420]
]

enemies = [
    [600, 420, 600, 1], [1000, 420, 1000, 1], [1400, 320, 1400, 1],
    [1900, 420, 1800, 1], [2200, 420, 2200, 1]  # y = 420 (как у 5-го врага)
]

cam_x = 0
collected = 0
total = len(coins)
game_over = victory = False


def collide(r1, r2):
    return (r1[0] < r2[0] + r2[2] and r1[0] + r1[2] > r2[0] and
            r1[1] < r2[1] + r2[3] and r1[1] + r1[3] > r2[1])


def restart():
    global px, py, vx, vy, coins, enemies, collected, game_over, victory, cam_x
    px, py, vx, vy = 100, 500, 0, 0
    coins[:] = [
        [330, 470], [530, 420], [730, 370], [930, 420], [1130, 370],
        [1330, 320], [1530, 370], [1730, 420], [1930, 470], [2130, 420]
    ]
    enemies[:] = [
        [600, 420, 600, 1], [1000, 420, 1000, 1], [1400, 320, 1400, 1],
        [1900, 420, 1800, 1], [2200, 420, 2200, 1]  # y = 420
    ]
    collected, game_over, victory, cam_x = 0, False, False, 0


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground and not game_over and not victory:
                vy, on_ground = -15, False
            if event.key == pygame.K_r and (game_over or victory): restart()
            if event.key == pygame.K_ESCAPE: running = False

    if not game_over and not victory:
        keys = pygame.key.get_pressed()
        vx = (-5 if keys[pygame.K_LEFT] else 5 if keys[pygame.K_RIGHT] else 0)

        px += vx
        rect = [px, py, 30, 30]
        for p in platforms:
            if collide(rect, p):
                if vx > 0:
                    px = p[0] - 30
                elif vx < 0:
                    px = p[0] + p[2]

        vy += 0.8
        py += vy
        rect = [px, py, 30, 30]
        on_ground = False
        for p in platforms:
            if collide(rect, p):
                if vy > 0:
                    py, vy, on_ground = p[1] - 30, 0, True
                elif vy < 0:
                    py = p[1] + p[3]
                    vy = 0

        rect = [px, py, 30, 30]
        for c in coins[:]:
            if collide(rect, [c[0], c[1], 15, 15]):
                coins.remove(c)
                collected += 1

        for e in enemies:
            e[0] += 2 * e[3]
            if abs(e[0] - e[2]) > 100: e[3] *= -1

        rect = [px, py, 30, 30]
        for e in enemies[:]:
            if collide(rect, [e[0], e[1], 30, 30]):
                if vy > 0 and py + 30 <= e[1] + 15:
                    enemies.remove(e)
                    vy = -7
                else:
                    game_over = True

        victory = len(coins) == 0
        if py > H: game_over = True
        cam_x = max(0, px - W // 2)

    screen.fill(SKY_BLUE)

    for p in platforms:
        color = BROWN if p[3] > 30 else GREEN
        pygame.draw.rect(screen, color, (p[0] - cam_x, p[1], p[2], p[3]))
        pygame.draw.rect(screen, BLACK, (p[0] - cam_x, p[1], p[2], p[3]), 2)

    for c in coins:
        x, y = c[0] - cam_x + 7, c[1] + 7
        pygame.draw.circle(screen, YELLOW, (x, y), 8)
        pygame.draw.circle(screen, BLACK, (x, y), 8, 2)

    for e in enemies:
        x, y = e[0] - cam_x, e[1]
        pygame.draw.rect(screen, RED, (x, y, 30, 30))
        pygame.draw.rect(screen, BLACK, (x, y, 30, 30), 2)
        pygame.draw.circle(screen, WHITE, (x + 22, y + 10), 4)
        pygame.draw.circle(screen, WHITE, (x + 8, y + 10), 4)
        pygame.draw.circle(screen, BLACK, (x + 22, y + 10), 2)
        pygame.draw.circle(screen, BLACK, (x + 8, y + 10), 2)

    x, y = px - cam_x, py
    pygame.draw.rect(screen, BLUE, (x, y, 30, 30))
    pygame.draw.rect(screen, BLACK, (x, y, 30, 30), 2)
    eye_x = x + (25 if vx > 0 else 5)
    pygame.draw.circle(screen, WHITE, (eye_x, y + 10), 5)
    pygame.draw.circle(screen, BLACK, (eye_x, y + 10), 2)

    screen.blit(font.render(f"Монеток: {collected}/{total}", True, BLACK), (10, 10))
    screen.blit(font.render("< >  SPACE  R  ESC", True, BLACK), (W - 220, H - 30))

    if victory or game_over:
        overlay = pygame.Surface((W, H))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        if victory:
            text = font.render("Ты победил!", True, GREEN)
            screen.blit(text, (W // 2 - 60, H // 2 - 50))
        else:
            text = font.render("Игра окончена", True, RED)
            screen.blit(text, (W // 2 - 90, H // 2 - 50))

        screen.blit(font.render("Нажми R чтобы играть снова", True, WHITE), (W // 2 - 170, H // 2))
        screen.blit(font.render("Нажми ESC для выхода", True, WHITE), (W // 2 - 130, H // 2 + 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()