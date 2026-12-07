import pygame
import button
from time import *
import sys


#pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.mixer.init()
pygame.mixer.music.load("/home/mads/Final_Project_Git/Final_Project/music_for_game.mp3")

pygame.mixer.music.play(-1)

pygame.mixer.music.stop()
pygame.quit()
sys.exit()