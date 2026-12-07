from picamera2 import Picamera2, Preview
from time import *

picam2 = Picamera2()
camera_config = picam2.create_preview_configuration()
picam2.configure(camera_config)
picam2.start_preview(Preview.QTGL)
picam2.start()
input("enter to take a picture")
picam2.capture_file("test.jpg")
