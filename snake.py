import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
BLACK, GREEN, RED, YELLOW, WHITE = (0, 0, 0), (0, 200, 0), (200,
                                                            0, 0), (255, 215, 0), (255, 255, 255)

try:
    pygame.mixer.music.load("background.mp3")
    pygame.mixer.music.play(-1)
except:
    pass

snake = [(100, 100), (90, 100), (80, 100)]
snake_dir = (CELL_SIZE, 0)
score, speed = 0, 10


def spawn_item():
    x = random.randrange(0, WIDTH // CELL_SIZE) * CELL_SIZE
    y = random.randrange(0, HEIGHT // CELL_SIZE) * CELL_SIZE
    return (x, y)


food, cherry, bomb = spawn_item(), spawn_item(), spawn_item()
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)


def draw_snake():
    for (x, y) in snake:
        pygame.draw.rect(screen, GREEN, (x, y, CELL_SIZE, CELL_SIZE))


def draw_items():
    pygame.draw.rect(screen, YELLOW, (food[0], food[1], CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, RED, (cherry[0], cherry[1], CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, WHITE, (bomb[0], bomb[1], CELL_SIZE, CELL_SIZE))


def show_score():
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def game_over():
    over_text = font.render("GAME OVER! Press Q to Quit", True, RED)
    screen.blit(over_text, (WIDTH//4, HEIGHT//2))
    pygame.display.flip()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                pygame.quit()
                sys.exit()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_dir != (0, CELL_SIZE):
                snake_dir = (0, -CELL_SIZE)
            elif event.key == pygame.K_DOWN and snake_dir != (0, -CELL_SIZE):
                snake_dir = (0, CELL_SIZE)
            elif event.key == pygame.K_LEFT and snake_dir != (CELL_SIZE, 0):
                snake_dir = (-CELL_SIZE, 0)
            elif event.key == pygame.K_RIGHT and snake_dir != (-CELL_SIZE, 0):
                snake_dir = (CELL_SIZE, 0)

    head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
    snake.insert(0, head)

    if head == food:
        score += 1
        food = spawn_item()
        speed += 0.5
    elif head == cherry:
        score += 3
        cherry = spawn_item()
        speed += 1
    elif head == bomb:
        game_over()
    else:
        snake.pop()

    if (head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT or head in snake[1:]):
        game_over()

    screen.fill(BLACK)
    draw_snake()
    draw_items()
    show_score()
    pygame.display.flip()
    clock.tick(speed)
