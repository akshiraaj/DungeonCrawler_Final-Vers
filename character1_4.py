import pygame
import constants


class Character(): 
    def __init__(self, x, y, length, width):
        self.rect = pygame.Rect (0, 0, length, width) #size of the character
        self.rect.center = (x, y) 


    def draw(self, surface,CharacterColor): 
        pygame.draw.rect(surface, CharacterColor, self.rect)



