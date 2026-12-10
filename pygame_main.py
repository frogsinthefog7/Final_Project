import pygame
from time import *
from game_state_manager import *
from picamera2 import Picamera2


mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

res = (400, 300)
pygame.display.set_caption("Sweet Hearts")
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button
picam2 = Picamera2()
config = picam2.create_preview_configuration(
    main={"size": res, "format": "BGR888"}
)
picam2.configure(config)
picam2.start()
screen_rect = screen.get_rect()
preview_rect = pygame.Rect((0,0), res)
preview_rect.center = screen_rect.center

#pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.mixer.init()
pygame.mixer.music.load(pi_path + "Music/SweetHeartsSong.mp3")
pygame.mixer.music.play(-1)

game = Game()

if __name__ == '__main__':
    game.run()