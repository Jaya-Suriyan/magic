import keyboard
import pyautogui as gui
import random
import time
 
stop_flag=False
def stop():
      global stop_flag
      stop_flag=True
 
def get_random_coordinates():
      x = random.randint(0, 1000)
      y = x // 2
      return x, y
 
def switch_windows(times=2, delay=0.2):
      keyboard.press('alt')
      for _ in range(times):
           keyboard.press_and_release('tab')
           time.sleep(delay)
      keyboard.release('alt')
 
keyboard.add_hotkey('esc', stop)
 
while not stop_flag:
        x, y = get_random_coordinates()
        gui.moveTo(x, y)
        time.sleep(10)
        switch_windows(3)
        time.sleep(10)
