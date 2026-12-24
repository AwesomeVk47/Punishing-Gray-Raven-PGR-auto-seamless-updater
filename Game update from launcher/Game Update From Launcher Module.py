import easyocr
import pyautogui
import cv2
import numpy as np
import time
import sys
import re

# Outside everything - load ONCE
reader = easyocr.Reader(['en'])

REGION = (885, 129, 963, 775)

def ww_game_update():
    target_word = "Update"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if target_word.lower() in text.lower():
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            #time.sleep(2)
            #pyautogui.moveTo(760, 500, duration=0.5)
            #time.sleep(2)
            #pyautogui.click()
            #time.sleep(2)
            #pyautogui.moveTo(1291, 710, duration=0.5)
            #time.sleep(2)
            #pyautogui.click()
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")
           


def ww_game_update_resume():
    target_word = "Continue download"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if target_word.lower() in text.lower():
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")
        
        
def ww_game_update_full_resource_select():
    target_word = "Full"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Full resource select")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")
        
        
        
def ww_game_update_full_resource_select_update():
    target_word = "Update Now"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if target_word.lower() in text.lower():
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")        





def ww_game_update_fail():
    target_word = "Retry"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if target_word.lower() in text.lower():
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")

# Run the function
#ww_game_update()
#ww_game_update_resume()
#ww_game_update_fail()

def ww_game_update_logic():
    target_word = "Start"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        #if target_word.lower() in text.lower():
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            time.sleep(2)
            sys.exit()
            
    if not found:
        ww_game_update()
        ww_game_update_resume()
        ww_game_update_full_resource_select()
        ww_game_update_full_resource_select_update()
        ww_game_update_fail()
            
            #found = True
            

    if not found:
        print(f"Could not find target word, probably updated")

while True:
    ww_game_update_logic()
    time.sleep(30)
    

