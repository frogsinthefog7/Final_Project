import pygame
import sys
import button
from time import *
from picamera2 import Picamera2

picam2 = Picamera2()

#make assets
mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button

Bedroom_button_image_pushed = pygame.image.load(pi_path + "Buttons/Bedroom_pushed.png").convert_alpha()
Bedroom_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Bedroom_unpushed.png").convert_alpha()
Camera_button_image_pushed = pygame.image.load(pi_path + "Buttons/Camera_pushed.png").convert_alpha()
Camera_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Camera_unpushed.png").convert_alpha()
DressUp_button_image_pushed = pygame.image.load(pi_path + "Buttons/Dress-up_pushed.png").convert_alpha()
DressUp_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Dress-up_unpushed.png").convert_alpha()
Music_button_image_pushed = pygame.image.load(pi_path + "Buttons/Music_pushed.png").convert_alpha()
Music_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Music_unpushed.png").convert_alpha()
Exit_button_image_pushed = pygame.image.load(pi_path + "Buttons/Exit_pushed.png").convert_alpha()
Exit_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Exit_unpushed.png").convert_alpha()

#create buttons instance
x = screen.get_width()
y = screen.get_height()

bedroom_button_pushed = button.Button((x*3/4), (y*2/16), Bedroom_button_image_pushed, (y//100))
bedroom_button_unpushed = button.Button((x*3/4), (y*2/16), Bedroom_button_image_unpushed, (y//100))
camera_button_pushed = button.Button((x*3/4), (y*6/16), Camera_button_image_pushed, (y//100))
camera_button_unpushed = button.Button((x*3/4), (y*6/16), Camera_button_image_unpushed, (y//100))
DressUp_button_pushed = button.Button((x*3/4), (y*10/16), DressUp_button_image_pushed, (y//100))
DressUp_button_unpushed = button.Button((x*3/4), (y*10/16), DressUp_button_image_unpushed, (y//100))
Music_button_pushed = button.Button((x*3/4), (y*14/16), Music_button_image_pushed, (y//100))
Music_button_unpushed = button.Button((x*3/4), (y*14/16), Music_button_image_unpushed, (y//100))
Exit_button_pushed = button.Button((x*1/8), (y*14.75/16), Exit_button_image_pushed, (y//150))
Exit_button_unpushed = button.Button((x*1/8), (y*14.75/16), Exit_button_image_unpushed, (y//150))

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button
        pygame.display.set_caption("SweetHearts")
        self.clock = pygame.time.Clock()
        self.running = True

        self.GameStateManager = GameStateManager('homescreen')
        self.homescreen = HomeScreen(self.screen, self.GameStateManager)
        self.music = Music(self.screen, self.GameStateManager)
        self.bedroom = Bedroom(self.screen, self.GameStateManager)
        self.camera = Camera(self.screen, self.GameStateManager)
        self.dressup = DressUp(self.screen,self.GameStateManager)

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

color_fill = (202,228,241)

class HomeScreen:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        self.display.fill(color_fill)

        if bedroom_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            camera_button_unpushed.draw(screen)
            DressUp_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_pushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('bedroom')
            
        if camera_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            camera_button_pushed.draw(screen)
            DressUp_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_unpushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('camera')
            
        if DressUp_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            DressUp_button_pushed.draw(screen)
            camera_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_unpushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('dressup')
            
        if Music_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            Music_button_pushed.draw(screen)
            camera_button_unpushed.draw(screen)
            DressUp_button_unpushed.draw(screen)
            bedroom_button_unpushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('music')

        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            camera_button_unpushed.draw(screen)
            DressUp_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_unpushed.draw(screen)
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.running = False

class Music:
    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        self.display.fill('blue')
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('blue')
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.running = False        

class Camera:
    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        self.display.fill('red')
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('red')
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            picam2.stop()
            game.running = False
        # Capture frame as a NumPy array
        frame = picam2.capture_array()
        
        # Convert buffer to a Pygame Surface and draw it
        img = pygame.image.frombuffer(frame.data, res, "RGB")
        img_rect = img.get_rect(center=screen.get_rect().center)
        screen.blit(img, img_rect)
        
        # Draw any Pygame UI/sprites on top here
        pygame.display.flip()

class Bedroom:
    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        self.display.fill('green')
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('green')
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.running = False

class DressUp:
    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        self.display.fill('orange')
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('orange')
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.running = False

class GameStateManager:
    def __init__(self, currentState):
        self.currentState = currentState

    def get_state(self):
        return self.currentState

    def set_state(self, state):
        self.currentState = state

game = Game()