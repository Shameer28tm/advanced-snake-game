import pygame
import sys
import random

pygame.init()

# ---------------- SETTINGS ----------------
WIDTH, HEIGHT = 640, 480
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Snake Game")
clock = pygame.time.Clock()

# ---------------- COLORS ----------------
BLACK = (10, 10, 10)
GREEN = (0, 220, 120)
RED = (255, 70, 70)
WHITE = (240, 240, 240)

font = pygame.font.SysFont("consolas", 22)
big_font = pygame.font.SysFont("consolas", 48)

# ---------------- FUNCTIONS ----------------
def spawn_food():
    return (
        random.randrange(0, WIDTH, BLOCK),
        random.randrange(0, HEIGHT, BLOCK)
    )

def reset_game():
    return {
        "snake": [(100,100), (80,100), (60,100)],
        "direction": "RIGHT",
        "food": spawn_food(),
        "score": 0,
        "speed": 8,
        "game_over": False
    }

game = reset_game()

def draw_text(text, x, y, color=WHITE, f=font):
    screen.blit(f.render(text, True, color), (x, y))

def draw_snake(snake):
    for i, block in enumerate(snake):
        color = (0, 220 - i*2, 120 + i)
        pygame.draw.rect(screen, color, (*block, BLOCK, BLOCK), border_radius=5)

def move_snake():
    x, y = game["snake"][0]

    if game["direction"] == "UP":
        y -= BLOCK
    elif game["direction"] == "DOWN":
        y += BLOCK
    elif game["direction"] == "LEFT":
        x -= BLOCK
    elif game["direction"] == "RIGHT":
        x += BLOCK

    # 🌐 PORTAL WALL SYSTEM (NO DEATH)
    if x >= WIDTH:
        x = 0
    elif x < 0:
        x = WIDTH - BLOCK

    if y >= HEIGHT:
        y = 0
    elif y < 0:
        y = HEIGHT - BLOCK

    new_head = (x, y)
    game["snake"].insert(0, new_head)

    # ✅ REAL COLLISION METHOD
    head_rect = pygame.Rect(x, y, BLOCK, BLOCK)
    food_rect = pygame.Rect(game["food"][0], game["food"][1], BLOCK, BLOCK)

    if head_rect.colliderect(food_rect):
        game["score"] += 10
        game["speed"] += 0.4
        game["food"] = spawn_food()
    else:
        game["snake"].pop()

    # ☠ ONLY BODY HIT = GAME OVER
    if new_head in game["snake"][1:]:
        game["game_over"] = True

# ---------------- GAME LOOP ----------------
while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if not game["game_over"]:
                if event.key == pygame.K_UP and game["direction"] != "DOWN":
                    game["direction"] = "UP"
                elif event.key == pygame.K_DOWN and game["direction"] != "UP":
                    game["direction"] = "DOWN"
                elif event.key == pygame.K_LEFT and game["direction"] != "RIGHT":
                    game["direction"] = "LEFT"
                elif event.key == pygame.K_RIGHT and game["direction"] != "LEFT":
                    game["direction"] = "RIGHT"
            else:
                if event.key == pygame.K_r:
                    game = reset_game()

    if not game["game_over"]:
        move_snake()

    screen.fill(BLACK)

    # FOOD
    pygame.draw.circle(
        screen,
        RED,
        (game["food"][0] + BLOCK//2, game["food"][1] + BLOCK//2),
        BLOCK//2
    )

    # SNAKE
    draw_snake(game["snake"])

    # UI
    draw_text(f"Score: {game['score']}", 10, 10)
    draw_text(f"Speed: {round(game['speed'],1)}", 10, 35)

    if game["game_over"]:
        draw_text("GAME OVER", WIDTH//2 - 140, HEIGHT//2 - 40, RED, big_font)
        draw_text("Press R to Restart", WIDTH//2 - 130, HEIGHT//2 + 10)

    pygame.display.update()
    clock.tick(game["speed"])
