import pygame
import pygame.camera

pygame.init()
pygame.camera.init()

# 1. Setup display and camera
screen = pygame.display.set_mode((1000, 800))
cam_list = pygame.camera.list_cameras()
cam = pygame.camera.Camera(cam_list[0], (640, 480))
cam.start()

# Assuming 'screen' is your main display surface and 'cam' is initialized
# screen = pygame.display.set_mode((800, 600))

# 1. Capture the image from the camera



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    img = cam.get_image()

    new_width = img.get_width() // 4
    new_height = img.get_height() // 4

    shrunk_img = pygame.transform.smoothscale(img, (new_width, new_height))

    flipped_image = pygame.transform.flip(shrunk_img, True, False)


    img_rect = flipped_image.get_rect(center=screen.get_rect().center)

    screen.blit(flipped_image, img_rect)
    pygame.display.flip()

cam.stop()
pygame.quit()
