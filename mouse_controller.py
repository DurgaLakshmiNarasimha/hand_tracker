import pyautogui

class MouseController:
    def __init__(self):
        self.screen_w, self.screen_h = pyautogui.size()

    def move(self, landmarks):
        index_finger = landmarks[8]  # tip of index finger

        x = int(index_finger.x * self.screen_w)
        y = int(index_finger.y * self.screen_h)

        pyautogui.moveTo(x, y)