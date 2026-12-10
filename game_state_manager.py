import pygame
import sys
from time import *
from picamera2 import Picamera2
from pygame_main import *
import Game_Screens

picam2 = Picamera2()

#make assets
mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button
        pygame.display.set_caption("SweetHearts")
        self.clock = pygame.time.Clock()
        self.running = True
        res = (400, 300)
        picam2 = Picamera2()
        config = picam2.create_preview_configuration(
            main={"size": res, "format": "BGR888"}
        )
        picam2.configure(config)
        picam2.start()
        screen_rect = self.screen.get_rect()
        preview_rect = pygame.Rect((0,0), res)
        preview_rect.center = screen_rect.center

        self.GameStateManager = GameStateManager('homescreen')
        self.homescreen = Game_Screens.HomeScreen(self.screen, self.GameStateManager)
        self.music = Game_Screens.Music(self.screen, self.GameStateManager)
        self.bedroom = Game_Screens.Bedroom(self.screen, self.GameStateManager)
        self.camera = Game_Screens.Camera(self.screen, self.GameStateManager)
        self.dressup = Game_Screens.DressUp(self.screen,self.GameStateManager)

        self.states = {'homescreen': self.homescreen, 'music': self.music, 'bedroom':self.bedroom, 'camera':self.camera, 'dressup':self.dressup}


    def run(self):
        color_fill = (202,228,241)
        while self.running:
            # poll for events
            # pygame.QUIT event means the user clicked X to close your window
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.states[self.GameStateManager.get_state()].run()


            # flip() the display to put your work on screen
            pygame.display.flip()
            pygame.display.update()
    
            self.clock.tick(60)  # limits FPS to 60

        pygame.mixer.music.stop()
        pygame.quit()
        sys.exit()

class GameStateManager:
    def __init__(self, currentState):
        self.currentState = currentState

    def get_state(self):
        return self.currentState

    def set_state(self, state):
        self.currentState = state


game = Game()