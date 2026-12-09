import pygame
from picamera2 import Picamera2

# 1. Initialize Pygame
pygame.init()
res = (400, 300)
screen = pygame.display.set_mode(res)
pygame.display.set_caption("Picamera2 + Pygame")
clock = pygame.time.Clock()

# 2. Configure Picamera2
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

# 3. Main Pygame Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Capture frame as a NumPy array
    frame = picam2.capture_array()

    # Convert buffer to a Pygame Surface and draw it
    img = pygame.image.frombuffer(frame.data, res, "RGB")
    img_rect = img.get_rect(center=screen.get_rect().center)
    screen.blit(img, img_rect)

    # Draw any Pygame UI/sprites on top here
    pygame.display.flip()
    clock.tick(30)

# 4. Cleanup
picam2.stop()
pygame.quit()
