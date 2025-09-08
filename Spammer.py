import keyboard
import pyautogui
import cv2
import numpy as np
import time


def find_img_location(image, threshold=0.9):
    needle_img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
    needle_w = needle_img.shape[1]
    needle_h = needle_img.shape[0]

    screenshot = pyautogui.screenshot()
    screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(screenshot, needle_img, cv2.TM_CCOEFF_NORMED)

    locations = np.where(result >= threshold)
    coordinates = []

    if locations[0].size > 0:
        print("Image found at locations:")
        for loc in zip(*locations[::-1]):
            center_x = int(loc[0] + needle_w // 2)
            center_y = int(loc[1] + needle_h // 2)
            coordinates.append((center_x, center_y))
            print(f"Center: ({center_x}, {center_y})")
        return coordinates
    else:
        print("Image not found on screen.")
        return []

image_paths = ['Images/Quack.png', 'Images/Airhorn.png', 'Images/Cricket.png', 'Images/Golf_Clap.png', 'Images/Sad_Horn.png', 'Images/Ba_Dum_Tss.png']

selected = [False for _ in range(len(image_paths))]
for i, img in enumerate(image_paths):
    selected[i] = True if input(f'Do you want {img}? (1 for Yes, 0 for No): ') == '1' else False

spam_coords = []

while True:
    coords = find_img_location('Images/Discord_Sounds.png')

    if coords:
        for i, img_path in enumerate(image_paths):
            if selected[i]:
                while True:
                    coords = find_img_location(img_path)

                    if coords:
                        spam_coords.append([coords[0][0], coords[0][1]])
                        break
        break

    else:
        coords = find_img_location('Images/Sound_Effects.png')
        if coords:
            pyautogui.moveTo(coords[0][0], coords[0][1])
            pyautogui.click()
            time.sleep(0.5)

while True:
    for coord in spam_coords:
        pyautogui.moveTo(coord[0], coord[1])
        pyautogui.click()
    if keyboard.is_pressed('q'):
        break