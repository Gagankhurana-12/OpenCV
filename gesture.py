import cv2
import os
from cvzone.HandTrackingModule import HandDetector
from pynput.keyboard import Key, Controller
import time

cap = cv2.VideoCapture(0)
cap.set(3, 640) 
cap.set(4, 480)  

detector = HandDetector(detectionCon=0.7, maxHands=2)

keyboard = Controller()

controller_active = False
last_toggle_time = time.time()  

COOLDOWN_TIME = 2 
last_action_time = {}  

gestures = {
    "scroll_up": (0, 1, 0, 0, 0),  
    "scroll_down": (0, 1, 0, 0, 0),  
    "dislike": (1, 0, 0, 0, 0),  
    "like": (1, 0, 0, 0, 0),  
    "sleep": (0, 0, 1, 0, 0),  
    "pause": (1, 1, 1, 1, 1), 
    "play": (0, 0, 0, 0, 0),  
    "activate": (1, 1, 1, 1, 1), 
}

while True:
    _, img = cap.read()
    hands, img = detector.findHands(img)

    current_time = time.time()

    if hands:
        for hand in hands:
            hand_type = hand["type"]  
            finger_state = tuple(detector.fingersUp(hand))

            if hand_type == "Right" and finger_state == gestures["activate"]:
                if current_time - last_toggle_time > 2:  
                    controller_active = not controller_active
                    print(f"🟢 Controller {'Activated' if controller_active else 'Deactivated'} 🛑")
                    last_toggle_time = current_time
                continue

            if controller_active:
                if hand_type == "Left" and finger_state == gestures["scroll_up"]:
                    if "scroll_up" not in last_action_time or current_time - last_action_time["scroll_up"] > COOLDOWN_TIME:
                        keyboard.press(Key.up)
                        keyboard.release(Key.up)
                        print("Scrolling Up")
                        last_action_time["scroll_up"] = current_time

                elif hand_type == "Right" and finger_state == gestures["scroll_down"]:
                    if "scroll_down" not in last_action_time or current_time - last_action_time["scroll_down"] > COOLDOWN_TIME:
                        keyboard.press(Key.down)
                        keyboard.release(Key.down)
                        print("Scrolling Down")
                        last_action_time["scroll_down"] = current_time



                elif finger_state == gestures["sleep"]:
                    if "sleep" not in last_action_time or current_time - last_action_time["sleep"] > COOLDOWN_TIME:
                        print("🔒 Locking Screen...")
                        time.sleep(2)

                        if os.name == "nt":  
                            keyboard.press(Key.esc)
                            keyboard.release(Key.esc)
                        last_action_time["sleep"] = current_time


                elif hand_type == "Left" and finger_state == gestures["pause"]:
                    if "pause" not in last_action_time or current_time - last_action_time["pause"] > COOLDOWN_TIME:
                        keyboard.press("k")
                        keyboard.release("k")
                        print("Paused")
                        last_action_time["pause"] = current_time



    small_img = cv2.resize(img, (720, 480))
    cv2.imshow("Gesture Controller", small_img)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()