import pygame


class Block_colide:
    def __init__(self, x, y):
        self.block_colide = pygame.Surface((30, 30))
        self.block_colide.fill('Black')
        self.block_colide_rect = self.block_colide.get_rect(topleft=(x, y))
