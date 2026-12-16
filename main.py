import pygame
import sys
from time import *
from picamera2 import Picamera2
import button
import threading
import RPi.GPIO as GPIO
from pn532 import *



#make assets
mac_path = '/Users/charlielehman/MadsPrograming/Final_Project/Final_Project/'
pi_path = '/home/mads/Final_Project_Git/Final_Project/'

pygame.init()
running = True
res = (400, 300)
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
pygame.display.set_caption("SweetHearts")
clock = pygame.time.Clock()

# 2. Configure Picamera2
picam2 = Picamera2()
config = picam2.create_preview_configuration(
    main={"size": res, "format": "BGR888"}
)
picam2.configure(config)
picam2.start()

pygame.mixer.init()
pygame.mixer.music.load(pi_path + "Music/SweetHeartsSong.mp3")
pygame.mixer.music.play(-1)



class Game:

    def __init__(self):
        self.GameStateManager = GameStateManager('homescreen')
        self.homescreen = HomeScreen(screen, self.GameStateManager)
        self.music = Music(screen, self.GameStateManager)
        self.bedroom = Bedroom(screen, self.GameStateManager)
        self.camera = Camera(screen, self.GameStateManager)
        self.dressup = DressUp(screen,self.GameStateManager)
        #self.blank = Blank(screen, self.GameStateManager)

        self.states = {'homescreen': self.homescreen, 'music': self.music, 'bedroom':self.bedroom, 'camera':self.camera, 'dressup':self.dressup}


    def run(self):
        color_fill = (202,228,241)
        global running
        while running:
            # poll for events
            # pygame.QUIT event means the user clicked X to close your window
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.states[self.GameStateManager.get_state()].run()


            # flip() the display to put your work on screen
            pygame.display.flip()
            pygame.display.update()
    
            clock.tick(30)  # limits FPS to 60

        pygame.mixer.music.stop()
        picam2.stop()
        picam2.close()
        pygame.quit()
        sys.exit()

class GameStateManager:
    def __init__(self, currentState):
        self.currentState = currentState

    def get_state(self):
        return self.currentState

    def set_state(self, state):
        self.currentState = state

x = screen.get_width()
y = screen.get_height()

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
Next_button_image_pushed = pygame.image.load(pi_path + "Buttons/Next_Pushed.png").convert_alpha()
Next_button_image_unpushed = pygame.image.load(pi_path + "Buttons/Next_Unpushed.png").convert_alpha()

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
Next_button_pushed = button.Button((x*7/8), (y*14.75/16), Next_button_image_pushed, (y//150))
Next_button_unpushed = button.Button((x*7/8), (y*14.75/16), Next_button_image_unpushed, (y//150))

class HomeScreen:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running
        self.display.fill(color_fill)

        """if bedroom_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            camera_button_unpushed.draw(screen)
            DressUp_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_pushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('bedroom')"""
            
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
            
        """if DressUp_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            DressUp_button_pushed.draw(screen)
            camera_button_unpushed.draw(screen)
            Music_button_unpushed.draw(screen)
            bedroom_button_unpushed.draw(screen)
            Exit_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            game.GameStateManager.set_state('dressup')"""
            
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
            running = False

class Music:
    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running

        self.display.fill(color_fill)
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('blue')
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            running = False       
        if Next_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            Exit_button_unpushed.draw(screen)
            Next_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            pygame.mixer.music.load(pi_path + "Music/CherryBombSong.mp3")
            pygame.mixer.music.play(-1)


            
 

class Camera:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running
        self.display.fill(color_fill)

        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            Exit_button_pushed.draw(screen)
            Next_button_unpushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            running = False

        if Next_button_unpushed.draw(screen) == True:
            self.display.fill(color_fill)
            Exit_button_unpushed.draw(screen)
            Next_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            picam2.capture_file("hello.jpg")


        # Capture frame as a NumPy array
        frame = picam2.capture_array()

        # Convert buffer to a Pygame Surface and draw it
        img = pygame.image.frombuffer(frame.data, res, "RGB")
        img_rect = img.get_rect(center=screen.get_rect().center)
        screen.blit(img, img_rect)

class Bedroom:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running
        self.display.fill(color_fill)
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('green')
            Exit_button_pushed.draw(screen)
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            running = False

class DressUp:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running
        self.display.fill(color_fill)
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('orange')
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            running = False

"""class Blank:

    def __init__(self, display, gamestatemanager):
        self.display = display
        self.gamestatemanager = gamestatemanager
    def run(self):
        global running
        self.display.fill(color_fill)
        if Exit_button_unpushed.draw(screen) == True:
            self.display.fill('orange')
            pygame.display.flip()
            pygame.display.update()
            sleep(.25)
            running = False
        nfc_reader()


#def nfc_reader():
    try:
        pn532 = PN532_SPI(debug=False, reset=20, cs=4)
        #pn532 = PN532_I2C(debug=False, reset=20, req=16)
        #pn532 = PN532_UART(debug=False, reset=20)

        ic, ver, rev, support = pn532.get_firmware_version()
        print('Found PN532 with firmware version: {0}.{1}'.format(ver, rev))

        # Configure PN532 to communicate with MiFare cards
        pn532.SAM_configuration()

        print('Waiting for RFID/NFC card...')
        while True:
            # Check if a card is available to read
            uid = pn532.read_passive_target(timeout=0.5)
            print('.', end="")
            # Try again if no card is available.
            if uid is None:
                continue
            print('Found card with UID:', [hex(i) for i in uid])
            game.GameStateManager.set_state('homescreen')
    except Exception as e:
        print(e)
    finally:
        GPIO.cleanup()

#def nfc_reader():
    global game
    try:
        pn532 = PN532_SPI(debug=False, reset=20, cs=4)
        #pn532 = PN532_I2C(debug=False, reset=20, req=16)
        #pn532 = PN532_UART(debug=False, reset=20)

        ic, ver, rev, support = pn532.get_firmware_version()
        print('Found PN532 with firmware version: {0}.{1}'.format(ver, rev))

        # Configure PN532 to communicate with MiFare cards
        pn532.SAM_configuration()

        print('Waiting for RFID/NFC card...')
        while True:
            # Check if a card is available to read
            uid = pn532.read_passive_target(timeout=0.5)
            print('.', end="")
            # Try again if no card is available.
            if uid is None:
                continue
            print('Found card with UID:', [hex(i) for i in uid])
            game.GameStateManager.set_state('homescreen')
    except Exception as e:
        print(e)
    finally:
        GPIO.cleanup()
"""


if __name__ == "__main__":
    game = Game()
    game.run()