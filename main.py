import pygame
from settings import *
from sprites import *

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 20)
        self.player_scores = [0, 0]
        self.current_player = 0

    def new(self):
        self.board = Board()

    def run(self):
        self.playing = True
        while self.playing:
            self.clock.tick(FPS)
            self.events()
            self.draw()
        else:
            self.end_screen()

    def draw(self):
        self.screen.fill(BGCOLOUR)
        self.board.draw(self.screen)
        s1 = self.font.render(f'Player 1: {self.player_scores[0]}', True, (255,255,255))
        s2 = self.font.render(f'Player 2: {self.player_scores[1]}', True, (255,255,255))
        turn = self.font.render(f"Turn: {'P1' if self.current_player==0 else 'P2'}", True, (255,255,255))
        self.screen.blit(s1, (5, HEIGHT - 70))
        self.screen.blit(s2, (5, HEIGHT - 50))
        self.screen.blit(turn, (5, HEIGHT - 30))
        pygame.display.flip()

    def check_end(self):
        for row in self.board.board_list:
            for tile in row:
                if not tile.revealed:
                    return False
        return True

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit(0)

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                col = mx // TILESIZE
                row = my // TILESIZE
                if 0 <= col < COLS and 0 <= row < ROWS:
                    tile = self.board.board_list[col][row]
                    if not tile.revealed:
                        if tile.type == 'T':
                            self.player_scores[self.current_player] += 100
                        elif tile.type == 'H':
                            self.player_scores[self.current_player] = max(0, self.player_scores[self.current_player] - 50)
                        tile.revealed = True
                        self.current_player = 1 - self.current_player

                if self.check_end():
                    self.playing = False

    def end_screen(self):
        print('Final scores: Player 1 =', self.player_scores[0], ', Player 2 =', self.player_scores[1])
        if self.player_scores[0] > self.player_scores[1]:
            print('Player 1 wins!')
        elif self.player_scores[1] > self.player_scores[0]:
            print('Player 2 wins!')
        else:
            print('It\'s a tie!')
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit(0)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return

if __name__ == '__main__':
    game = Game()
    while True:
        game.new()
        game.run()
