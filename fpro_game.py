import pygame 
from fpro_set import *

class Game:
    def __init__(self):
        self.screen = pygame.display.get_surface()
        #背景
        self.in_bg_img =pygame.image.load('assets/pict/uchuu.jpeg')
        self.bg_img =pygame.transform.scale(self.in_bg_img,(WIDTH,HEIGHT))
        self.bg_y = 0
        #背景が動くスピード
        self.move_sp = 1
        
    def move_bg(self):
        #0からHEIGHTまで背景が移動
        self.bg_y = (self.bg_y + self.move_sp) % HEIGHT
        #移動してるように見せるため２枚の画像を動かす
        self.screen.blit(self.bg_img,(0,self.bg_y - HEIGHT))
        self.screen.blit(self.bg_img,(0,self.bg_y))
        
        
    def run(self):
        self.move_bg()