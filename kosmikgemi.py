import pygame 
import sys

pygame.init()

WIDTH=800
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Kosmik gemi')

clock=pygame.time.Clock()

class kosmikgemi:
    def __init__(self):
        self.width=50
        self.height=40
        self.x=WIDTH//2-self.width//2
        self.y=HEIGHT-60
        self.speed=5


    def draw(self):
        pygame.draw.rect(screen,(0,255,0))
        pass
