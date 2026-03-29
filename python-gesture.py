#!/usr/bin/env python3
import time
import subprocess
import pyautogui
from pynput import mouse, keyboard
try:
    import setproctitle
    setproctitle.setproctitle("python-gesture")
except ImportError:
    pass

THRESHOLD = 25
controller = keyboard.Controller()
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False

class GestureManager:
    def __init__(self):
        self.start_x, self.start_y = 0, 0
        self.gesture_path = ""
        self.last_dir = ""
        self.is_active = False

    def get_active_window(self):
        try:
            active_id = subprocess.check_output(["xdotool", "getactivewindow"]).strip()
            out = subprocess.check_output(["xprop", "-id", active_id, "WM_CLASS"]).decode()
            return any(b in out.lower() for b in ["firefox", "chrome", "brave", "chromium", "helium"])
        except:
            return True

    def handle_action(self, path):
        if not self.get_active_window(): return
        
        gestures = {
            "L":  [keyboard.Key.ctrl, keyboard.Key.shift, keyboard.Key.tab],
            "R":  [keyboard.Key.ctrl, keyboard.Key.tab],
            "U":  [keyboard.Key.ctrl, 'w'],
            "LU": [keyboard.Key.home],
            "LD": [keyboard.Key.end],
            "RU": [keyboard.Key.ctrl, keyboard.Key.shift, 't'],
            "RD": [keyboard.Key.ctrl, 't'],
        }

        if path == "D":
            subprocess.Popen(["paplay", "/home/lenoarch/Projects/python-gesture/bottle-pop.mp3"])
            time.sleep(0.05) 
            pyautogui.moveTo(960, 300)
            pyautogui.dragTo(960, 640, duration=0.2, button='right')
        elif path in gestures:
            keys = gestures[path]
            for key in keys: controller.press(key)
            for key in reversed(keys): controller.release(key)

    def on_click(self, x, y, button, pressed):
        if button == mouse.Button.middle:
            if pressed:
                if not self.get_active_window():
                    self.is_active = False
                    return
                self.is_active = True
                self.start_x, self.start_y = x, y
                self.gesture_path, self.last_dir = "", ""
            else:
                if self.is_active and self.gesture_path:
                    self.handle_action(self.gesture_path)
                self.is_active = False

    def on_move(self, x, y):
        if not self.is_active: return
        dx, dy = x - self.start_x, y - self.start_y
        if abs(dx) > THRESHOLD or abs(dy) > THRESHOLD:
            new_dir = ("R" if dx > 0 else "L") if abs(dx) > abs(dy) else ("D" if dy > 0 else "U")
            if new_dir != self.last_dir:
                self.gesture_path += new_dir
                self.last_dir = new_dir
            self.start_x, self.start_y = x, y

gm = GestureManager()

# WE GO BACK TO suppress=False. 
# xbindkeys is now doing the "blocking" for us safely.
with mouse.Listener(on_click=gm.on_click, on_move=gm.on_move, suppress=False) as listener:
    listener.join()
