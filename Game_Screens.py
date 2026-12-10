import pygame
from game_state_manager import *
import button
from picamera2 import Picamera2

screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
x = screen.get_width()
y = screen.get_height()
mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'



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
        img = pygame.image.frombuffer(frame.data, (400, 300), "RGB")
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