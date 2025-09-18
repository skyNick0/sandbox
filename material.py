from random import choice
# Коди матеріалів

EMPTY = 0
SAND = 1
WOOD = 2
WATER = 3
FIRE = 4
ERASER = 5
# Кольори
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
BLUE = (0, 0, 255)
ORANGE = (255, 100, 0)
FIRE_COLORS = [
    (255, 180, 50),  # жовтий
    (255, 100, 0),   # яскраво-помаранчевий
    (200, 30, 0)     # червоний жар
]


# Функція малювання матеріалів
def draw_cell(screen, x, y, cell_size, material):
    import pygame
    if material == SAND:
        pygame.draw.rect(screen, YELLOW, (x*cell_size, y*cell_size, cell_size, cell_size))
    elif material == WOOD:
        pygame.draw.rect(screen, BROWN, (x*cell_size, y*cell_size, cell_size, cell_size))
    elif material == WATER:
        pygame.draw.rect(screen, BLUE, (x * cell_size, y * cell_size, cell_size, cell_size))
    elif material == FIRE:
        COLOR = choice(FIRE_COLORS)
        pygame.draw.rect(screen, COLOR, (x * cell_size, y * cell_size, cell_size, cell_size))

