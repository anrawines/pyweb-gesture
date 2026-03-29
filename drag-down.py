#!/usr/bin/env python3

import pyautogui
import time

def smooth_drag():
    pyautogui.PAUSE = 0
    
    pyautogui.moveTo(960, 300) 
    
    pyautogui.dragTo(960, 640, duration=0.2, button='right') 

if __name__ == "__main__":
    smooth_drag()
