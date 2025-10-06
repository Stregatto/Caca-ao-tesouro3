import random, pygame
from settings import *

class Tile:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.rect = pygame.Rect(x*TILESIZE, y*TILESIZE, TILESIZE, TILESIZE)
        self.type = '.'
        self.value = 0
        self.revealed = False

    def draw(self, surface):
        if not self.revealed:
            surface.blit(tile_hidden, (self.rect.x, self.rect.y))
        else:
            if self.type == 'T':
                surface.blit(tile_treasure, (self.rect.x, self.rect.y))
            elif self.type == 'H':
                surface.blit(tile_hole, (self.rect.x, self.rect.y))
            elif self.type == 'N':
                if self.value == 0:
                    surface.blit(tile_empty, (self.rect.x, self.rect.y))
                else:
                    surface.blit(tile_number_surfaces[self.value-1], (self.rect.x, self.rect.y))

    def __repr__(self):
        if self.type == '.': return '.'
        return self.type if self.type in ('T','H') else 'N'

class Board:
    def __init__(self):
        global tile_hidden, tile_treasure, tile_hole, tile_empty, tile_number_surfaces
        if tile_hidden is None:
            tile_hidden = pygame.transform.scale(pygame.image.load(os.path.join(os.path.dirname(__file__), 'assets', 'TileHidden.png')), (TILESIZE, TILESIZE))
            tile_treasure = pygame.transform.scale(pygame.image.load(os.path.join(os.path.dirname(__file__), 'assets', 'TileTreasure.png')), (TILESIZE, TILESIZE))
            tile_hole = pygame.transform.scale(pygame.image.load(os.path.join(os.path.dirname(__file__), 'assets', 'TileHole.png')), (TILESIZE, TILESIZE))
            tile_empty = pygame.transform.scale(pygame.image.load(os.path.join(os.path.dirname(__file__), 'assets', 'TileEmpty.png')), (TILESIZE, TILESIZE))
            tile_number_surfaces = [pygame.transform.scale(pygame.image.load(os.path.join(os.path.dirname(__file__), 'assets', f'Tile{i}.png')), (TILESIZE, TILESIZE)) for i in range(1,5)]

        self.board_list = [[Tile(col, row) for row in range(ROWS)] for col in range(COLS)]
        self.place_objects()
        self.place_numbers()

    def place_objects(self):
        treasures = 6
        holes = 3
        placed = 0
        while placed < treasures:
            x = random.randint(0, COLS-1)
            y = random.randint(0, ROWS-1)
            if self.board_list[x][y].type == '.':
                self.board_list[x][y].type = 'T'
                placed += 1
        placed = 0
        while placed < holes:
            x = random.randint(0, COLS-1)
            y = random.randint(0, ROWS-1)
            if self.board_list[x][y].type == '.':
                self.board_list[x][y].type = 'H'
                placed += 1

    def is_inside(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS

    def check_neighbours(self, x, y):
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
        total = 0
        for dx, dy in dirs:
            nx, ny = x+dx, y+dy
            if self.is_inside(nx, ny) and self.board_list[nx][ny].type == 'T':
                total += 1
        return total

    def place_numbers(self):
        for x in range(COLS):
            for y in range(ROWS):
                if self.board_list[x][y].type == '.':
                    cnt = self.check_neighbours(x, y)
                    self.board_list[x][y].value = cnt
                    self.board_list[x][y].type = 'N'

    def draw(self, screen):
        for col in range(COLS):
            for row in range(ROWS):
                self.board_list[col][row].draw(screen)

    def display_board(self):
        for row in [[str(t) for t in col] for col in self.board_list]:
            print(row)
