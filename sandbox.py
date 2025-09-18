import pygame
from material import EMPTY, SAND, WOOD, WATER, FIRE,ERASER, draw_cell
from random import*

# Налаштування
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 4
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

TOOLBAR_HEIGHT = 40  # Висота панелі матеріалів

# Кольори
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
WHITE = (200, 200, 200)

# Ініціалізація
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Сітка для частинок (нижче панелі)
grid = [[EMPTY for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

# Поточний вибраний матеріал
current_material = SAND

# Кнопки матеріалів (x, y, ширина, висота, матеріал)
buttons = [
    pygame.Rect(10, 5, 60, 30),   # Пісок
    pygame.Rect(80, 5, 60, 30), # Дерево
    pygame.Rect(150, 5, 60, 30), #Вода
    pygame.Rect(220, 5, 60, 30), # Вогонь
    pygame.Rect(290, 5, 60, 30)
]

running = True
while running:
    screen.fill(BLACK)

    # Обробка подій
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            # Клік по toolbar
            if my < TOOLBAR_HEIGHT:
                if buttons[0].collidepoint(mx, my):
                    current_material = SAND
                elif buttons[1].collidepoint(mx, my):
                    current_material = WOOD
                elif buttons[2].collidepoint(mx, my):
                    current_material = WATER
                elif buttons[3].collidepoint(mx, my):
                    current_material = FIRE
                elif buttons[4].collidepoint(mx, my):
                    current_material = ERASER

    # Малювання матеріалів мишкою (нижче панелі)
    mx, my = pygame.mouse.get_pos()
    gx, gy = mx // CELL_SIZE, my // CELL_SIZE
    if my > TOOLBAR_HEIGHT:  # щоб не малювати на панелі
        if pygame.mouse.get_pressed()[0]:
            if 0 <= gx < GRID_WIDTH and 0 <= gy < GRID_HEIGHT:
                if current_material == ERASER:
                    grid[gy][gx] = EMPTY
                else:
                    grid[gy][gx] = current_material

    # Оновлення фізики (як було)
    for y in range(GRID_HEIGHT-2, -1, -1):
        for x in range(GRID_WIDTH):
            if grid[y][x] == SAND and grid[y+1][x] == EMPTY:
                grid[y][x] = EMPTY
                grid[y+1][x] = SAND
            elif grid[y][x] == WATER:
                # Падіння вниз
                if grid[y + 1][x] == EMPTY:
                    grid[y][x] = EMPTY
                    grid[y + 1][x] = WATER
                # Якщо під низом зайнято — розтікається вбік
                else:
                    dx = choice([-1, 1])  # випадково вліво або вправо
                    if 0 <= x + dx < GRID_WIDTH and grid[y][x + dx] == EMPTY:
                        grid[y][x] = EMPTY
                        grid[y][x + dx] = WATER
            elif grid[y][x] == FIRE:
                # Вогонь зникає через кілька кадрів
                if randint(0, 50) == 0:  # шанс погаснути
                    grid[y][x] = EMPTY
                else:
                    # Вогонь може підпалити дерево
                    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT:
                            if grid[ny][nx] == WOOD:
                                grid[ny][nx] = FIRE

    # Малювання світу
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            if grid[y][x] != EMPTY:
                draw_cell(screen, x, y, CELL_SIZE, grid[y][x])

    # Малювання toolbar
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, TOOLBAR_HEIGHT))
    pygame.draw.rect(screen, WHITE, buttons[0], 2)
    pygame.draw.rect(screen, WHITE, buttons[1], 2)
    pygame.draw.rect(screen, WHITE, buttons[2], 2)
    pygame.draw.rect(screen, WHITE, buttons[3], 2)
    pygame.draw.rect(screen, WHITE, buttons[4], 2)




    # Текст назв матеріалів
    font = pygame.font.SysFont(None, 24)
    sand_text = font.render("SAND", True, WHITE)
    wood_text = font.render("TREE", True, WHITE)
    water_text = font.render("WATER", True, WHITE)
    fire_text = font.render("FIRE", True, WHITE)
    eraser_text = font.render("Erase", True, WHITE)


    screen.blit(sand_text, (15, 10))
    screen.blit(wood_text, (85, 10))
    screen.blit(water_text, (155, 10))
    screen.blit(fire_text, (225, 10))
    screen.blit(eraser_text, (295, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
