import pygame
from time import *
from game_state_manager import *
from picamera2 import Picamera2
import button

mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

res = (400, 300)
screen = pygame.display.set_mode(res)
pygame.display.set_caption("Picamera2 + Pygame")
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button

res = (400, 300)
picam2 = Picamera2()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)#add ,pygame.FULLSCREEN to make it not have an x out button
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

color_fill = (202,228,241)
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

if __name__ == '__main__':
    game.run()