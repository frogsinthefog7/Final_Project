import pygame
from time import *
import game_state_manager
from picamera2 import Picamera2

mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button
pygame.display.set_caption("SweetHearts")
clock = pygame.time.Clock()
running = True

picam2 = Picamera2()
res = (400, 300)
config = picam2.create_preview_configuration(
    main={"size": res, "format": "BGR888"}
)
picam2.configure(config)
picam2.start()
pygame.mixer.init()
pygame.mixer.music.load(pi_path + "Music/SweetHeartsSong.mp3")
pygame.mixer.music.play(-1)

game = Game()

if __name__ == '__main__':
    game = game_state_manager.Game()
    game.run()