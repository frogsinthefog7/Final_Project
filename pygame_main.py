import pygame
from time import *
from game_state_manager import *


#pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.mixer.init()
pygame.mixer.music.load(mac_path + "Music/SweetHeartsSong.mp3")
pygame.mixer.music.play(-1)

if __name__ == '__main__':
    game.run()