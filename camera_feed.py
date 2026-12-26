import pygame
import pygame.camera
from pygame.locals import *


pygame.init()
pygame.camera.init()

class Capture:
    def __init__(self):

        self.size = (1250,700) 
        self.display = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.clist = pygame.camera.list_cameras()
        if not self.clist:
            raise ValueError("no cameras detected")
        self.cam = pygame.camera.Camera(self.clist[0], self.size)
        self.cam.start()
        self.snapshot = pygame.surface.Surface(self.size, 0, self.display)
        self.CROP_WIDTH, self.CROP_HEIGHT = 300, 300
        self.cropped_surface = pygame.Surface((self.CROP_WIDTH, self.CROP_HEIGHT))


    def get_and_flip(self):
        if self.cam.query_image():
            self.snapshot = self.cam.get_image(self.snapshot)

        new_width = self.snapshot.get_width() // 2
        new_height = self.snapshot.get_height() // 2

        shrunk_img = pygame.transform.smoothscale(self.snapshot, (new_width, new_height))

        flipped_image = pygame.transform.flip(shrunk_img, True, False)


        img_rect = flipped_image.get_rect(center=self.display.get_rect().center)

        self.display.blit(flipped_image, img_rect)
        pygame.display.flip()

    """def main(self):
        running = True
        while running:
            events = pygame.event.get()
            for e in events:
                if e.type == QUIT:
                    self.cam.stop()
                    running = False

            self.get_and_flip()
        pygame.quit()"""

#capture = Capture()

#capture.main()



