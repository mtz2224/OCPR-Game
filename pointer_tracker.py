import pyautogui
from PIL import ImageGrab
import time
target_color = [
    (255, 71, 87),  # أحمر
    (46, 204, 113), # أخضر
    (52, 152, 219)  # أزرق
]

game_region = (421, 178, 950, 577)

print("Starting in 3 seconds...")
time.sleep(3)

try:
    while True:
        found = False
        screenshot = ImageGrab.grab(bbox=game_region)

        width, height = screenshot.size

        for x in range(0, width, 10):
            for y in range(0, height, 10):
                r, g, b = screenshot.getpixel((x, y))

                if (r, g, b) in target_color:

                    pyautogui.click(x + game_region[0], y + game_region[1])
                    found = True
                    break
                if found:
                    break
except KeyboardInterrupt:
    print("Exiting...")